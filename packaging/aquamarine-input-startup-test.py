#!/usr/bin/env python3
"""Compile the patched readiness methods against an isolated event model.

Run in a C++ build environment: python3 packaging/aquamarine-input-startup-test.py
No real input devices, session changes or network access are used.
"""
from pathlib import Path
import os
import subprocess
import tempfile
import sys

patch = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent / 'aquamarine-0.15.1-publish-startup-inputs.patch'
# Reconstruct the new side of the hunks so the test executes the implementation
# shipped by the RPM patch rather than an independent copy of its algorithm.
new = '\n'.join(line[1:] for line in patch.read_text().splitlines()
                if line[:1] in ('+', ' ') and not line.startswith('+++'))
def method(signature):
    start = new.index(signature)
    brace = new.index('{', start)
    depth = 1
    end = brace + 1
    while depth:
        depth += (new[end] == '{') - (new[end] == '}')
        end += 1
    return new[start:end]

source = r'''
#include <cassert>
#include <functional>
#include <iostream>
#include <memory>
#include <vector>
template<class T> using SP = std::shared_ptr<T>;
struct Node {};
using IKeyboard=Node; using IPointer=Node; using ITouch=Node;
using ISwitch=Node; using ITablet=Node; using ITabletPad=Node; using ITabletTool=Node;
struct Signal {
    int count=0;
    std::function<void()> callback;
    void emit(SP<Node> node) { assert(node); ++count; if(callback) callback(); }
};
struct Backend {
    bool ready=false;
    struct { Signal newKeyboard,newPointer,newTouch,newSwitch,newTablet,newTabletPad,newTabletTool; } events;
};
namespace Aquamarine {
struct CLibinputDevice;
struct CSession {
    SP<Backend> backend=std::make_shared<Backend>();
    std::vector<SP<CLibinputDevice>> libinputDevices;
    void onReady();
};
struct CLibinputDevice {
    SP<CSession> session;
    bool announced=false;
    SP<Node> keyboard,mouse,touch,switchy,tablet,tabletPad;
    std::vector<SP<Node>> tabletTools;
    void announce();
};
}
'''
source += '\n' + method('void Aquamarine::CSession::onReady()')
source += '\n' + method('void Aquamarine::CLibinputDevice::announce()')
source += r'''
int main() {
    using namespace Aquamarine;
    auto session=std::make_shared<CSession>();
    auto early=std::make_shared<CLibinputDevice>(); early->session=session;
    early->keyboard=std::make_shared<Node>(); early->mouse=std::make_shared<Node>();
    early->touch=std::make_shared<Node>(); early->switchy=std::make_shared<Node>();
    early->tablet=std::make_shared<Node>(); early->tabletPad=std::make_shared<Node>();
    early->tabletTools.push_back(std::make_shared<Node>());
    session->libinputDevices.push_back(early);
    // Startup enumeration can run repeatedly before listeners are ready.
    early->announce(); session->onReady(); early->announce();
    auto& events=session->backend->events;
    assert(events.newKeyboard.count==0 && !early->announced);
    auto removed=std::make_shared<CLibinputDevice>(); removed->session=session;
    removed->keyboard=std::make_shared<Node>(); session->libinputDevices.push_back(removed);
    removed->announce(); session->libinputDevices.pop_back();
    // Listener reentrancy and repeated readiness must not publish duplicates.
    events.newKeyboard.callback=[&] { early->announce(); session->onReady(); };
    session->backend->ready=true; session->onReady(); session->onReady();
    assert(early->announced && !removed->announced);
    assert(events.newKeyboard.count==1 && events.newPointer.count==1);
    assert(events.newTouch.count==1 && events.newSwitch.count==1);
    assert(events.newTablet.count==1 && events.newTabletPad.count==1 && events.newTabletTool.count==1);
    // Devices discovered after readiness publish immediately, exactly once.
    auto hotplug=std::make_shared<CLibinputDevice>(); hotplug->session=session;
    hotplug->keyboard=std::make_shared<Node>(); session->libinputDevices.push_back(hotplug);
    hotplug->announce(); hotplug->announce(); session->onReady();
    assert(events.newKeyboard.count==2 && events.newPointer.count==1);
    std::cout << "PASS: early enumeration, removed-before-ready devices, repeated readiness, reentrant listeners, hotplug and all input capability announcements\n";
}
'''
with tempfile.TemporaryDirectory(prefix='strata-aquamarine-input-') as temp:
    cpp = Path(temp) / 'test.cpp'
    exe = Path(temp) / 'test'
    cpp.write_text(source)
    subprocess.run([os.environ.get('CXX', 'g++'), '-std=c++20', '-Wall', '-Wextra', '-Werror', str(cpp), '-o', str(exe)], check=True)
    subprocess.run([str(exe)], check=True)
