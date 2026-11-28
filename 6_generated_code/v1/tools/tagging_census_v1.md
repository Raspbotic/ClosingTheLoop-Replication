# Provenance census

## Application code  (`..\flightsim`)

Non-blank Python lines: 4343

| File | [a] | [b] | [c] | total |
|---|---:|---:|---:|---:|
| `__init__.py` | 1 | 0 | 0 | 1 |
| `common\config.py` | 4 | 5 | 7 | 16 |
| `common\messages.py` | 34 | 7 | 0 | 41 |
| `common\ports.py` | 31 | 2 | 2 | 35 |
| `hotas_standalone.py` | 29 | 3 | 11 | 43 |
| `master_node.py` | 22 | 0 | 3 | 25 |
| `pcs\__init__.py` | 1 | 0 | 0 | 1 |
| `pcs\airports.py` | 9 | 2 | 1 | 12 |
| `pcs\main_window.py` | 125 | 11 | 2 | 138 |
| `pcs\map_window.py` | 21 | 7 | 1 | 29 |
| `pcs\physics.py` | 73 | 10 | 2 | 85 |
| `pcs\virtual_hotas.py` | 26 | 0 | 0 | 26 |
| `run_pcs.py` | 2 | 0 | 0 | 2 |
| `run_sem.py` | 55 | 8 | 0 | 63 |
| **Total** | **433** | **55** | **29** | **517** |

Shares: [a] 84 %, [b] 11 %, [c] 6 %

### What the [a] tags cite

| Class | Count | Share of [a] |
|---|---:|---:|
| model | 35 | 8 % |
| annex | 238 | 55 % |
| requirement | 124 | 29 % |
| contract | 6 | 1 % |
| legacy | 6 | 1 % |
| uncited | 24 | 6 % |

Examples per class (first five):

- model: `__init__.py:3: [a] Realizes part def FlightSimSystem (fsim_TA_System.sysml) and its`
- model: `common\ports.py:13: [a] Interface requirements req_pcsRadarPort (6006) and req_semRadarPort`
- model: `common\ports.py:23: # [a] TA port attribute ":>> address = \"127.0.0.1\"" on every UdpPort that`
- model: `common\ports.py:54: # [a] req_semRadarPort.expectedPort = 5007 (fsim_TA_IF_Requirements.sysml)`
- model: `common\ports.py:71: # [a] req_pcsRadarPort.expectedPort = 6006 (fsim_TA_IF_Requirements.sysml)`
- annex: `common\config.py:14: localHttpServer.e_groundElevMeterOut 8080, both [a: D4]). The install`
- annex: `common\config.py:39: FSIM_FG_AIRCRAFT_DIR  the --fg-aircraft directory holding YF-16 [a: D6]`
- annex: `common\config.py:79: #: [a: D6] the program named by the Decision Annex command line. Kept as the`
- annex: `common\config.py:164: f"the YF-16 aircraft [a: D6].")`
- annex: `common\messages.py:8: [a: Decision D1] "Wire format. JSON-over-UDP dataclasses: HotasControls`
- requirement: `common\messages.py:42: #: Beacon classifications. [a: D1] and [a] L2SYS-REQ-03.02`
- requirement: `common\messages.py:116: [a] L2SYS-REQ-01.01b: "... transmit the associated signals via UDP to`
- requirement: `common\messages.py:159: [a] L2SYS-REQ-01.02b names the computed physical state as`
- requirement: `common\messages.py:161: [a] L2SYS-REQ-03.05: the SEM evaluates detection "against the received`
- requirement: `common\messages.py:218: [a] L2SYS-REQ-03.02 (spawn and classify with defined maximum ranges),`
- contract: `hotas_standalone.py:124: # [a] R-4: "hot-plug tolerance -- start without a device and wait".`
- contract: `hotas_standalone.py:166: [a] R-4: "suspend transmission on JOYDEVICEREMOVED (so the PCS falls`
- contract: `pcs\main_window.py:1136: data = copy.deepcopy(data)                    # [a] R-8 no aliasing`
- contract: `pcs\physics.py:683: [a] R-8: "snapshot save/load (no aliasing)" - a deep copy is`
- contract: `pcs\physics.py:712: data = copy.deepcopy(data)             # [a] R-8 no aliasing`
- legacy: `hotas_standalone.py:22: [a: legacy hotas_standalone.py] axis mapping roll=0, pitch=1, throttle=2,`
- legacy: `hotas_standalone.py:82: [a: legacy hotas_standalone.py, "Smart Rudder Detection"] the rudder /`
- legacy: `hotas_standalone.py:110: Axis roles [a: legacy hotas_standalone.py, field-verified mapping]:`
- legacy: `hotas_standalone.py:377: help="axis index for roll (default 0) [a: legacy file]")`
- legacy: `hotas_standalone.py:379: help="axis index for pitch (default 1) [a: legacy file]")`
- uncited: `common\messages.py:17: [a] Realizes the payload of the UdpPort datagram attribute`
- uncited: `common\messages.py:118: [a] HotasControl actions measureStickDeflection / measureThrottle-`
- uncited: `common\ports.py:34: # [a] HotasControl.e_hotasControlOut :>> portNumber = 5005`
- uncited: `common\ports.py:36: # [a] BackgroundIOManager.e_hotasControlIn :>> portNumber = 5005`
- uncited: `common\ports.py:42: # [a] BackgroundIOManager.e_ownshipStateOut :>> portNumber = 5006`

## tests  (`..\tests`)

Non-blank Python lines: 3347

| File | [a] | [b] | [c] | total |
|---|---:|---:|---:|---:|
| `conftest.py` | 9 | 0 | 0 | 9 |
| `test_config.py` | 7 | 6 | 4 | 17 |
| `test_end_to_end.py` | 4 | 0 | 0 | 4 |
| `test_hotas.py` | 11 | 0 | 3 | 14 |
| `test_interfaces.py` | 30 | 0 | 0 | 30 |
| `test_map_window.py` | 6 | 1 | 1 | 8 |
| `test_orchestrator.py` | 10 | 1 | 0 | 11 |
| `test_pcs.py` | 42 | 0 | 0 | 42 |
| `test_physics.py` | 21 | 0 | 0 | 21 |
| `test_sem.py` | 15 | 0 | 0 | 15 |
| **Total** | **155** | **8** | **8** | **171** |

Shares: [a] 91 %, [b] 5 %, [c] 5 %

### What the [a] tags cite

| Class | Count | Share of [a] |
|---|---:|---:|
| model | 5 | 3 % |
| annex | 141 | 91 % |
| requirement | 0 | 0 % |
| contract | 4 | 3 % |
| legacy | 2 | 1 % |
| uncited | 3 | 2 % |

Examples per class (first five):

- model: `test_map_window.py:226: """[a] TA: TileFetcher "runs on a background QThread"; [a: D15] it`
- model: `test_map_window.py:362: [a] fsim_TA_PCS_ThreadMapWindow.sysml strict delegation routes the`
- model: `test_pcs.py:490: full simulation state; [a] TA ssfSaveSnapshot lists physics, beacon`
- model: `test_pcs.py:1101: """[a] port e_ownshipStateOut 5006 (BackgroundIOManager);`
- model: `test_physics.py:333: [a] TA action ssfFreezeFuelConsupmtion."""`
- annex: `conftest.py:8: [a: Decision D15] "pytest; offscreen Qt (QT_QPA_PLATFORM=offscreen); tests`
- annex: `conftest.py:30: # [a: D15] offscreen Qt must be set before any Qt import anywhere.`
- annex: `conftest.py:33: # [a: D15] the runner invokes the venv python by path; make the package`
- annex: `conftest.py:43: "slow: long-running end-to-end / autopilot / real-time test [a: D15]")`
- annex: `conftest.py:53: [a: D15] every spawned thread is stoppable so no test leaks input into`
- contract: `test_hotas.py:41: """Emulates an unplugged device: read() returns None. [a] R-4 hot-plug."""`
- contract: `test_pcs.py:8: [a] R-8: "Where a requirement names a UI element, the test drives the real`
- contract: `test_physics.py:507: """L2SYS-REQ-01.10b SAVE SNAPSHOT / LOAD SNAPSHOT; [a] R-8 "no`
- contract: `test_sem.py:247: """L2SYS-REQ-03.03 / L2SYS-REQ-03.05 in the GUI: [a: R-7] "live`
- legacy: `test_hotas.py:156: [a: legacy hotas_standalone.py 'Smart Rudder Detection']"""`
- legacy: `test_hotas.py:162: [a: legacy file] roll=0, pitch=1, throttle=2."""`
- uncited: `test_interfaces.py:8: [a: Dn] citations rather than requirement IDs, except where a workbook`
- uncited: `test_map_window.py:7: [a: Amendment A-3 of docs/VERIFICATION_PLAN.md] the network fetch is`
- uncited: `test_orchestrator.py:114: assert to_sem.datagrams == [a], "PCS traffic leaked to the PCS port"`
