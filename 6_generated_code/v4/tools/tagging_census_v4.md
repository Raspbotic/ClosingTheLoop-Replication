# Provenance census

## Application code  (`..\flightsim`)

Non-blank Python lines: 2937

| File | [a] | [b] | [c] | total |
|---|---:|---:|---:|---:|
| `common\cots.py` | 9 | 0 | 3 | 12 |
| `common\messages.py` | 10 | 3 | 5 | 18 |
| `common\observe.py` | 0 | 0 | 1 | 1 |
| `common\ports.py` | 20 | 1 | 3 | 24 |
| `hotas\hotas_standalone.py` | 15 | 5 | 3 | 23 |
| `orch\master_node.py` | 8 | 0 | 0 | 8 |
| `pcs\airfields.py` | 5 | 0 | 5 | 10 |
| `pcs\app.py` | 9 | 0 | 4 | 13 |
| `pcs\autopilot.py` | 5 | 0 | 0 | 5 |
| `pcs\fgnetfdm.py` | 2 | 0 | 2 | 4 |
| `pcs\gpws.py` | 6 | 0 | 2 | 8 |
| `pcs\instruments.py` | 4 | 0 | 0 | 4 |
| `pcs\io_manager.py` | 14 | 0 | 0 | 14 |
| `pcs\map_window.py` | 6 | 0 | 6 | 12 |
| `pcs\physics.py` | 34 | 8 | 8 | 50 |
| `pcs\ui_manager.py` | 20 | 0 | 0 | 20 |
| `pcs\virtual_hotas.py` | 8 | 1 | 0 | 9 |
| `sem\radar.py` | 6 | 0 | 2 | 8 |
| `sem\run_sem.py` | 20 | 0 | 4 | 24 |
| **Total** | **201** | **18** | **48** | **267** |

Shares: [a] 75 %, [b] 7 %, [c] 18 %

### What the [a] tags cite

| Class | Count | Share of [a] |
|---|---:|---:|
| model | 45 | 22 % |
| annex | 100 | 50 % |
| requirement | 51 | 25 % |
| contract | 0 | 0 % |
| legacy | 0 | 0 % |
| uncited | 5 | 2 % |

Examples per class (first five):

- model: `common\cots.py:19: DEFAULT_AIRCRAFT = "f16"  # [a: fsim_TA_PCS_ThreadFlightSim_UIM.sysml#ssfLaunchOtwView "aircraft type (e.g. f1`
- model: `common\ports.py:7: LOOPBACK = "127.0.0.1"  # [a: fsim_TA_PCS_ThreadFlightSim_BkgIOM.sysml#BackgroundIOManager::e_ownshipStateOut `
- model: `common\ports.py:10: HOTAS_CONTROL_PORT = 5005  # [a: fsim_TA_Peripherals.sysml#HotasControl::e_hotasControlOut] [a: fsim_TA_PCS_Th`
- model: `common\ports.py:10: HOTAS_CONTROL_PORT = 5005  # [a: fsim_TA_Peripherals.sysml#HotasControl::e_hotasControlOut] [a: fsim_TA_PCS_Th`
- model: `common\ports.py:12: PCS_OWNSHIP_OUT_PORT = 5006  # [a: fsim_TA_PCS_ThreadFlightSim_BkgIOM.sysml#BackgroundIOManager::e_ownshipStat`
- annex: `common\cots.py:1: """Visual-system (FlightGear) location and command line. [a: Behaviour B4]`
- annex: `common\cots.py:63: """Argument vector built in one place from named parts. [a: Behaviour B4]`
- annex: `common\cots.py:68: "fdm": "--fdm=null",  # FDM disabled in the visual system [a: Behaviour B4]`
- annex: `common\cots.py:74: "js0": "--prop:/input/joysticks/js[0]=0",  # joystick inputs disabled [a: Behaviour B4] syntax [c]`
- annex: `common\cots.py:90: """Launch the visual system. Never raises; reports through `log`. [a: Behaviour B4]"""`
- requirement: `common\messages.py:17: CLASSIFICATIONS = ("FRIEND", "FOE", "UNKNOWN")  # [a: L2SYS-REQ-03.02]`
- requirement: `common\ports.py:30: PHYSICS_RATE_HZ = 120.0     # [a: L2SYS-REQ-01.02b] [a: fsim_TA_PCS_ThreadPhysics.sysml#cyclicExecutionLoop "1`
- requirement: `hotas\hotas_standalone.py:3: [a: L2SYS-REQ-01.01b] Continuously polls joystick axes, throttle lever and buttons and`
- requirement: `orch\master_node.py:3: [a: L2SYS-REQ-04.01] Exchanges state variables between the tactical databus and the`
- requirement: `orch\master_node.py:35: self.sock.setblocking(False)  # [a: L2SYS-REQ-04.01] non-blocking`
- uncited: `common\cots.py:5: No version number of the tool appears here. [a: Conv]`
- uncited: `common\cots.py:39: """Return the executable path or None. All machine access injectable. [a: Conv]"""`
- uncited: `hotas\hotas_standalone.py:92: """Hardware-free synthetic source. Clock injectable. [a: Conv]"""`
- uncited: `hotas\hotas_standalone.py:114: import pygame  # lazy [a: Conv]`
- uncited: `hotas\hotas_standalone.py:179: Rate from ports.HOTAS_RATE_HZ; stoppable via stop_event. [a: Conv]"""`

## tests  (`..\tests`)

Non-blank Python lines: 1478

| File | [a] | [b] | [c] | total |
|---|---:|---:|---:|---:|
| `conftest.py` | 2 | 0 | 0 | 2 |
| `run_tests.bat` | 1 | 0 | 0 | 1 |
| `test_airfields.py` | 2 | 0 | 0 | 2 |
| `test_common.py` | 3 | 0 | 0 | 3 |
| `test_e2e.py` | 1 | 0 | 0 | 1 |
| `test_fgnetfdm.py` | 2 | 0 | 0 | 2 |
| `test_gpws.py` | 1 | 0 | 0 | 1 |
| `test_hotas.py` | 2 | 0 | 0 | 2 |
| `test_integration.py` | 1 | 0 | 0 | 1 |
| `test_io.py` | 2 | 0 | 0 | 2 |
| `test_map.py` | 1 | 0 | 0 | 1 |
| `test_measurements.py` | 1 | 0 | 0 | 1 |
| `test_orch.py` | 2 | 1 | 0 | 3 |
| `test_pcs.py` | 3 | 0 | 0 | 3 |
| `test_physics.py` | 3 | 1 | 0 | 4 |
| `test_radar.py` | 1 | 0 | 0 | 1 |
| `test_sem.py` | 1 | 0 | 0 | 1 |
| **Total** | **29** | **2** | **0** | **31** |

Shares: [a] 94 %, [b] 6 %, [c] 0 %

### What the [a] tags cite

| Class | Count | Share of [a] |
|---|---:|---:|
| model | 8 | 28 % |
| annex | 15 | 52 % |
| requirement | 2 | 7 % |
| contract | 0 | 0 % |
| legacy | 0 | 0 % |
| uncited | 4 | 14 % |

Examples per class (first five):

- model: `test_e2e.py:1: """E2E: every TA process in one process space over the real ports. [a: fsim_TA_System.sysml]`
- model: `test_fgnetfdm.py:1: """C-B13 FGNetFDM layout. [a: Behaviour B13] [a: fsim_TA_IF_Requirements.sysml#req_pcsNativeFdmOutPort]"""`
- model: `test_integration.py:2: [a: fsim_TA_System.sysml#FlightSimSystem]"""`
- model: `test_io.py:1: """C-B7 terrain endpoint handling. [a: Behaviour B7] [a: fsim_TA_PCS_ThreadFlightSim_BkgIOM.sysml#terrainEleva`
- model: `test_map.py:2: [a: fsim_TA_PCS_ThreadMapWindow.sysml#ThreadMapWindow]"""`
- annex: `test_airfields.py:1: """C-B11 airfield seed and override. [a: Behaviour B11] [a: L2SYS-REQ-01.04]"""`
- annex: `test_common.py:1: """Conformance rows C-PORT, C-B1, C-B2, C-B4. [a: Behaviour B1] [a: Behaviour B2] [a: Behaviour B4]"""`
- annex: `test_common.py:1: """Conformance rows C-PORT, C-B1, C-B2, C-B4. [a: Behaviour B1] [a: Behaviour B2] [a: Behaviour B4]"""`
- annex: `test_common.py:1: """Conformance rows C-PORT, C-B1, C-B2, C-B4. [a: Behaviour B1] [a: Behaviour B2] [a: Behaviour B4]"""`
- annex: `test_fgnetfdm.py:1: """C-B13 FGNetFDM layout. [a: Behaviour B13] [a: fsim_TA_IF_Requirements.sysml#req_pcsNativeFdmOutPort]"""`
- requirement: `test_airfields.py:1: """C-B11 airfield seed and override. [a: Behaviour B11] [a: L2SYS-REQ-01.04]"""`
- requirement: `test_hotas.py:1: """HOTAS transmitter rows. [a: L2SYS-REQ-01.01b] [a: Behaviour B5]"""`
- uncited: `conftest.py:1: """Suite configuration. [a: Conv] offscreen Qt, real ports, stoppable threads.`
- uncited: `conftest.py:72: """[a: Conv] every spawned thread stoppable and joined in teardown."""`
- uncited: `run_tests.bat:2: rem Runs the regression suite with the fsim venv interpreter by explicit path. [a: Conv]`
- uncited: `test_measurements.py:2: [a: Conv] a library upgrade that reverses one fails here. See docs/MEASUREMENTS.md."""`
