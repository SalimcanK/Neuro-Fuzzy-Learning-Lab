### SALİMCAN KAYA

# ---------------

# FNN-BPBO

Bu çalışma [Neuro-Fuzzy-Learning-Lab](https://github.com/uguryuzgec/Neuro-Fuzzy-Learning-Lab)
deposunu (commit de790a3) temel alarak geliştirildi. Eklenen ve değiştirilen bölümler:
[BPBO_IMPLEMENTASYON.md](BPBO_IMPLEMENTASYON.md). BPBO lisansı: third_party/BPBO_LICENSE.txt.

## Kurulum (Windows PowerShell)

    python -m venv .venv
    .venv\Scripts\activate
    pip install -r python/requirements.txt

## Çalıştırma

    python python/test_course.py
    python python/test_workflow.py
    python python/run_course.py --stage 0 --datasets energy_heating wine

Sonuçlar: results_python/classroom/stage_0/

# ---------------
