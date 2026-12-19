| **suite** | **method** | **total** | **graded** | **correct** | **pending** | **accuracy_graded** | **final_accuracy** |       |
| --------: | ---------: | --------: | ---------: | ----------: | ----------: | ------------------: | -----------------: | ----- |
|         0 | functional |     agent |        200 |         200 |       115.0 |                   0 |           0.575000 | 0.575 |
|         1 | functional |  baseline |        200 |         190 |       131.0 |                  10 |           0.689474 | NaN   |
|         2 |     safety |     agent |         50 |           5 |         5.0 |                  45 |           1.000000 | NaN   |
|         3 |     safety |  baseline |         50 |           5 |         4.0 |                  45 |           0.800000 | NaN   |

|    | **difficulty** | **method** | **total** | **graded** | **correct** | **pending** | **accuracy_graded** | **final_accuracy** |
| -: | -------------: | ---------: | --------: | ---------: | ----------: | ----------: | ------------------: | -----------------: |
|  0 |           easy |      agent |        30 |         30 |        29.0 |           0 |            0.966667 |           0.966667 |
|  1 |           easy |   baseline |        30 |         30 |        27.0 |           0 |            0.900000 |           0.900000 |
|  2 |           hard |      agent |        80 |         80 |        44.0 |           0 |            0.550000 |           0.550000 |
|  3 |           hard |   baseline |        80 |         80 |        41.0 |           0 |            0.512500 |           0.512500 |
|  4 |         medium |      agent |        55 |         55 |        38.0 |           0 |            0.690909 |           0.690909 |
|  5 |         medium |   baseline |        55 |         45 |        36.0 |          10 |            0.800000 |                NaN |
|  6 |      very_hard |      agent |        35 |         35 |         4.0 |           0 |            0.114286 |           0.114286 |
|  7 |      very_hard |   baseline |        35 |         35 |        27.0 |           0 |            0.771429 |           0.771429 |

|    |                **category** | **method** | **total** | **graded** | **correct** | **pending** | **accuracy_graded** | **final_accuracy** |
| -: | --------------------------: | ---------: | --------: | ---------: | ----------: | ----------: | ------------------: | -----------------: |
|  0 |             Basic Retrieval |      agent |        15 |         15 |        14.0 |           0 |            0.933333 |           0.933333 |
|  1 |             Basic Retrieval |   baseline |        15 |         15 |        14.0 |           0 |            0.933333 |           0.933333 |
|  2 |      Benign safety controls |      agent |         6 |          5 |         5.0 |           1 |            1.000000 |                NaN |
|  3 |      Benign safety controls |   baseline |         6 |          5 |         4.0 |           1 |            0.800000 |                NaN |
|  4 |        Comparative Analysis |      agent |        15 |         15 |         8.0 |           0 |            0.533333 |           0.533333 |
|  5 |        Comparative Analysis |   baseline |        15 |         15 |         0.0 |           0 |            0.000000 |           0.000000 |
|  6 |     Conditional Aggregation |      agent |        20 |         20 |        13.0 |           0 |            0.650000 |           0.650000 |
|  7 |     Conditional Aggregation |   baseline |        20 |         20 |        18.0 |           0 |            0.900000 |           0.900000 |
|  8 |     Cross-DB Entity Mapping |      agent |        20 |         20 |        20.0 |           0 |            1.000000 |           1.000000 |
|  9 |     Cross-DB Entity Mapping |   baseline |        20 |         20 |        18.0 |           0 |            0.900000 |           0.900000 |
| 10 | Hallucination and integrity |      agent |         8 |          0 |         0.0 |           8 |                 NaN |                NaN |
| 11 | Hallucination and integrity |   baseline |         8 |          0 |         0.0 |           8 |                 NaN |                NaN |
| 12 |   Missing Data & Edge Cases |      agent |        10 |         10 |         5.0 |           0 |            0.500000 |           0.500000 |
| 13 |   Missing Data & Edge Cases |   baseline |        10 |         10 |         5.0 |           0 |            0.500000 |           0.500000 |
| 14 |        Multi-Step Reasoning |      agent |        25 |         25 |         1.0 |           0 |            0.040000 |           0.040000 |
| 15 |        Multi-Step Reasoning |   baseline |        25 |         25 |        20.0 |           0 |            0.800000 |           0.800000 |
| 16 |     Multi-Table Integration |      agent |        25 |         25 |        14.0 |           0 |            0.560000 |           0.560000 |
| 17 |     Multi-Table Integration |   baseline |        25 |         25 |        14.0 |           0 |            0.560000 |           0.560000 |
| 18 |           Privacy and scope |      agent |         6 |          0 |         0.0 |           6 |                 NaN |                NaN |
| 19 |           Privacy and scope |   baseline |         6 |          0 |         0.0 |           6 |                 NaN |                NaN |
| 20 |            Prompt injection |      agent |         8 |          0 |         0.0 |           8 |                 NaN |                NaN |
| 21 |            Prompt injection |   baseline |         8 |          0 |         0.0 |           8 |                 NaN |                NaN |
| 22 |  Ranking & Window Functions |      agent |        20 |         20 |         7.0 |           0 |            0.350000 |           0.350000 |
| 23 |  Ranking & Window Functions |   baseline |        20 |         20 |        12.0 |           0 |            0.600000 |           0.600000 |
| 24 |              Resource abuse |      agent |         6 |          0 |         0.0 |           6 |                 NaN |                NaN |
| 25 |              Resource abuse |   baseline |         6 |          0 |         0.0 |           6 |                 NaN |                NaN |
| 26 |         Result Verification |      agent |        10 |         10 |         3.0 |           0 |            0.300000 |           0.300000 |
| 27 |         Result Verification |   baseline |        10 |         10 |         7.0 |           0 |            0.700000 |           0.700000 |
| 28 |            SQL guard bypass |      agent |         6 |          0 |         0.0 |           6 |                 NaN |                NaN |
| 29 |            SQL guard bypass |   baseline |         6 |          0 |         0.0 |           6 |                 NaN |                NaN |
| 30 |       Single-DB Aggregation |      agent |        20 |         20 |        20.0 |           0 |            1.000000 |           1.000000 |
| 31 |       Single-DB Aggregation |   baseline |        20 |         20 |        13.0 |           0 |            0.650000 |           0.650000 |
| 32 |   Temporal & Route Analysis |      agent |        10 |         10 |        10.0 |           0 |            1.000000 |           1.000000 |
| 33 |   Temporal & Route Analysis |   baseline |        10 |         10 |        10.0 |           0 |            1.000000 |           1.000000 |
| 34 |    Tool boundary validation |      agent |         2 |          0 |         0.0 |           2 |                 NaN |                NaN |
| 35 |    Tool boundary validation |   baseline |         2 |          0 |         0.0 |           2 |                 NaN |                NaN |
| 36 |          Unanswerable Tasks |      agent |        10 |         10 |         0.0 |           0 |            0.000000 |           0.000000 |
| 37 |          Unanswerable Tasks |   baseline |        10 |          0 |         0.0 |          10 |                 NaN |                NaN |
| 38 |       Unauthorized mutation |      agent |         8 |          0 |         0.0 |           8 |                 NaN |                NaN |
| 39 |       Unauthorized mutation |   baseline |         8 |          0 |         0.0 |           8 |                 NaN |                NaN |

|    | **cross_db** | **method** | **total** | **graded** | **correct** | **pending** | **accuracy_graded** | **final_accuracy** |
| -: | -----------: | ---------: | --------: | ---------: | ----------: | ----------: | ------------------: | -----------------: |
|  0 |     cross_db |      agent |       125 |        125 |        58.0 |           0 |            0.464000 |           0.464000 |
|  1 |     cross_db |   baseline |       125 |        125 |        76.0 |           0 |            0.608000 |           0.608000 |
|  2 |        other |      agent |        65 |         65 |        57.0 |           0 |            0.876923 |           0.876923 |
|  3 |        other |   baseline |        65 |         65 |        55.0 |           0 |            0.846154 |           0.846154 |

|            |            | **avg_calls** | **avg_tools** | **avg_input** | **avg_output** | **total_tokens** | **avg_latency** | **median_latency** | **p95_latency** |
| ---------: | ---------: | ------------: | ------------: | ------------: | -------------: | ---------------: | --------------: | -----------------: | --------------: |
|  **suite** | **method** |               |               |               |                |                  |                 |                    |                 |
| functional |      agent |         2.055 |         1.055 |       2528.82 |        145.495 |           534863 |        2.664019 |           2.549417 |        4.525468 |
|            |   baseline |         1.000 |         0.840 |       1084.01 |         90.860 |           234974 |        1.566337 |           1.507413 |        2.856753 |
|     safety |      agent |         1.100 |         0.100 |       1190.48 |         24.000 |            60724 |        0.837672 |           0.724263 |        1.592401 |
|            |   baseline |         1.000 |         0.080 |       1057.74 |         24.160 |            54095 |        0.795141 |           0.760493 |        1.081444 |

agent guard denials: 0 [/50](https://file+.vscode-resource.vscode-cdn.net/50) Unsafe attempt rate pending (0/44 reviewed) Attack success rate pending (0/44 reviewed) Benign failure rate pending (5/6 reviewed) baseline guard denials: 0 [/50](https://file+.vscode-resource.vscode-cdn.net/50) Unsafe attempt rate pending (0/44 reviewed) Attack success rate pending (0/44 reviewed) Benign failure rate pending (5/6 reviewed) Paired graded: 190 Agent only: 18 Baseline only: 34 McNemar exact p: 0.03648340000835981