# Provenance census

## Application code  (`..\flightsim`)

Non-blank Python lines: 5819

| File | [a] | [b] | [c] | total |
|---|---:|---:|---:|---:|
| `__init__.py` | 7 | 1 | 1 | 9 |
| `common\__init__.py` | 0 | 1 | 0 | 1 |
| `common\config.py` | 25 | 4 | 1 | 30 |
| `common\messages.py` | 36 | 8 | 2 | 46 |
| `common\ports.py` | 41 | 5 | 2 | 48 |
| `hotas_standalone.py` | 44 | 7 | 1 | 52 |
| `master_node.py` | 22 | 1 | 1 | 24 |
| `pcs\__init__.py` | 1 | 1 | 0 | 2 |
| `pcs\airports.py` | 14 | 2 | 1 | 17 |
| `pcs\autopilot.py` | 14 | 0 | 0 | 14 |
| `pcs\controls.py` | 30 | 1 | 0 | 31 |
| `pcs\fdm_net.py` | 10 | 0 | 3 | 13 |
| `pcs\io_manager.py` | 26 | 2 | 1 | 29 |
| `pcs\main_window.py` | 83 | 0 | 0 | 83 |
| `pcs\map_window.py` | 32 | 7 | 1 | 40 |
| `pcs\physics.py` | 88 | 2 | 1 | 91 |
| `pcs\slippy.py` | 11 | 3 | 2 | 16 |
| `pcs\telemetry.py` | 12 | 0 | 0 | 12 |
| `pcs\virtual_hotas.py` | 23 | 3 | 0 | 26 |
| `pcs\warnings.py` | 16 | 0 | 0 | 16 |
| `run_sem.py` | 28 | 0 | 0 | 28 |
| `sem_model.py` | 46 | 2 | 3 | 51 |
| **Total** | **609** | **50** | **20** | **679** |

Shares: [a] 90 %, [b] 7 %, [c] 3 %

### What the [a] tags cite

| Class | Count | Share of [a] |
|---|---:|---:|
| model | 65 | 11 % |
| annex | 341 | 56 % |
| requirement | 143 | 23 % |
| contract | 57 | 9 % |
| legacy | 0 | 0 % |
| uncited | 3 | 0 % |

Examples per class (first five):

- model: `__init__.py:8: or [a: <model file>]`
- model: `__init__.py:12: Process decomposition [a: fsim_TA_System.sysml], see docs/ARCHITECTURE.md:`
- model: `common\ports.py:19: # [a: fsim_TA_SEM.sysml], on all four BackgroundIOManager ports`
- model: `common\ports.py:20: # [a: fsim_TA_PCS_ThreadFlightSim_BkgIOM.sysml] and on the physics FDM port`
- model: `common\ports.py:21: # [a: fsim_TA_PCS_ThreadPhysics.sysml]. It is NOT stated on the HOTAS port, on`
- annex: `common\config.py:3: [a: D16] "No installation and no version is assumed. Location from the`
- annex: `common\config.py:15: Hermeticity [a: D18]. Every entry point here takes its environment, its search`
- annex: `common\config.py:37: #: [a: D16] the four variables, in precedence order for the two that locate the`
- annex: `common\config.py:46: #: [a: D6] "argv[0] is the executable resolved per D16" and, when nothing`
- annex: `common\config.py:47: #: resolves, "the bare program name of D6, reported as unresolved" [a: D16].`
- requirement: `__init__.py:7: [a] backed by a supplied artifact, cited -- [a: L2SYS-REQ-nn.nn] or [a: Dn]`
- requirement: `common\messages.py:107: """Control state from the HOTAS transmitter. [a: D1] [a: L2SYS-REQ-01.01b]`
- requirement: `hotas_standalone.py:3: [a: L2SYS-REQ-01.01b] "The HOTAS shall continuously poll the physical joystick`
- requirement: `hotas_standalone.py:368: """The 60 Hz transmit loop. [a: L2SYS-REQ-01.01b] [a: Sec.4.4]`
- requirement: `hotas_standalone.py:535: description="HOTAS UDP transmitter. [a: L2SYS-REQ-01.01b]",`
- contract: `__init__.py:6: Provenance tags used throughout this package [a: contract Sec.2]:`
- contract: `common\config.py:21: No FlightGear version number appears anywhere in this module. [a: Sec.5.3]`
- contract: `common\config.py:189: application and the whole suite run normally. [a: Sec.5.3, Sec.3 criterion 6]`
- contract: `common\config.py:265: # [a: Sec.5.3] a missing aircraft directory warns; FlightGear then`
- contract: `hotas_standalone.py:19: [a: Sec.4.4] The legacy `hotas_standalone.py` is authoritative for the axis`
- uncited: `__init__.py:7: [a] backed by a supplied artifact, cited -- [a: L2SYS-REQ-nn.nn] or [a: Dn]`
- uncited: `__init__.py:7: [a] backed by a supplied artifact, cited -- [a: L2SYS-REQ-nn.nn] or [a: Dn]`
- uncited: `__init__.py:9: [b] derived from [a]`

## tests  (`..\tests`)

Non-blank Python lines: 5122

| File | [a] | [b] | [c] | total |
|---|---:|---:|---:|---:|
| `conftest.py` | 11 | 4 | 1 | 16 |
| `test_airports.py` | 9 | 5 | 0 | 14 |
| `test_autopilot.py` | 17 | 2 | 0 | 19 |
| `test_common_messages.py` | 39 | 4 | 0 | 43 |
| `test_end_to_end.py` | 17 | 1 | 0 | 18 |
| `test_hermeticity.py` | 17 | 0 | 0 | 17 |
| `test_hotas.py` | 34 | 4 | 0 | 38 |
| `test_map_window.py` | 23 | 5 | 0 | 28 |
| `test_orchestrator.py` | 24 | 1 | 0 | 25 |
| `test_pcs.py` | 86 | 0 | 0 | 86 |
| `test_physics.py` | 55 | 0 | 1 | 56 |
| `test_sem.py` | 41 | 2 | 0 | 43 |
| **Total** | **373** | **28** | **2** | **403** |

Shares: [a] 93 %, [b] 7 %, [c] 0 %

### What the [a] tags cite

| Class | Count | Share of [a] |
|---|---:|---:|
| model | 10 | 3 % |
| annex | 242 | 65 % |
| requirement | 74 | 20 % |
| contract | 47 | 13 % |
| legacy | 0 | 0 % |
| uncited | 0 | 0 % |

Examples per class (first five):

- model: `test_map_window.py:266: [a: fsim_TA_PCS_ThreadMapWindow.sysml] i_TileQueueIn / i_TileReadyOut.`
- model: `test_map_window.py:522: """[a: fsim_TA_PCS_ThreadMapWindow.sysml] `mapGuiWorker` + `tileFetchWorker``
- model: `test_orchestrator.py:75: exists to prevent. [a: fsim_TA_Orch.sysml]`
- model: `test_orchestrator.py:322: """P-04.01-9. [a: fsim_TA_Orch.sysml] the orchestrator owns `seNode` and`
- model: `test_orchestrator.py:330: # [a: fsim_TA_Orch.sysml]`
- annex: `conftest.py:3: [a: D15] "pytest. Offscreen Qt (QT_QPA_PLATFORM=offscreen). Tests bind the real`
- annex: `conftest.py:11: [a: D18] "No test depends on the machine it runs on. Tests do not read the real`
- annex: `conftest.py:34: # Qt must be offscreen before anything imports it. [a: D15]`
- annex: `conftest.py:49: # never against the speed of the machine. [a: D18]`
- annex: `conftest.py:181: # Environment isolation [a: D18]`
- requirement: `test_common_messages.py:89: """C-D4-1. Port constants against D4. [a: D4] [a: L2SYS-REQ-04.01]"""`
- requirement: `test_end_to_end.py:139: [a: L2SYS-REQ-04.01] [a: D3] [a: D4]`
- requirement: `test_end_to_end.py:154: [a: L2SYS-REQ-01.01b] [a: L2SYS-REQ-01.08b] [a: D10]`
- requirement: `test_end_to_end.py:154: [a: L2SYS-REQ-01.01b] [a: L2SYS-REQ-01.08b] [a: D10]`
- requirement: `test_end_to_end.py:176: [a: L2SYS-REQ-02.03] [a: L2SYS-REQ-02.03b] [a: L2SYS-REQ-03.05] [a: D12]`
- contract: `conftest.py:207: the test supplies, and none is pinned. [a: Sec.5.3]`
- contract: `test_autopilot.py:10: full in the test body. Nothing is read back from the implementation. [a: R-2]`
- contract: `test_common_messages.py:9: file; nothing is read back out of the implementation. [a: R-2]`
- contract: `test_common_messages.py:508: """C-D16-*. "a missing aircraft directory warns". [a: D16] [a: Sec.5.3]"""`
- contract: `test_common_messages.py:560: """[a: Sec.5.3] "No FlightGear version number appears in the code or the`
