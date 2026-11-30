window.BENCHMARK_DATA = {
  "lastUpdate": 1796031454862,
  "repoUrl": "https://github.com/m-abdelfattah-rd/open-ATS",
  "entries": {
    "Benchmark": [
      {
        "commit": {
          "author": {
            "email": "mohamed.abdelfattah.selem+rd@gmail.com",
            "name": "m-abdelfattah-rd",
            "username": "m-abdelfattah-rd"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "7a6a2ef0b436a8f43c708daf30050300e01998fa",
          "message": "Rename 4-resume_ml.docx to tests/fixtures/resume_ml.docx",
          "timestamp": "2026-11-30T11:32:17+02:00",
          "tree_id": "7404ea82c22df1db0778b64ad4fa15cbca42105a",
          "url": "https://github.com/m-abdelfattah-rd/open-ATS/commit/7a6a2ef0b436a8f43c708daf30050300e01998fa"
        },
        "date": 1796031454443,
        "tool": "pytest",
        "benches": [
          {
            "name": "tests/test_bench_score.py::test_score_bench_no_jd",
            "value": 344.3487188484833,
            "unit": "iter/sec",
            "range": "stddev: 0.0005333033412254443",
            "extra": "mean: 2.904032874999629 msec\nrounds: 8"
          },
          {
            "name": "tests/test_bench_score.py::test_score_bench_with_jd",
            "value": 305.0401850787805,
            "unit": "iter/sec",
            "range": "stddev: 0.00027730586309324736",
            "extra": "mean: 3.278256600000873 msec\nrounds: 5"
          }
        ]
      }
    ]
  }
}