# FNN-BPBO değişiklikleri (Sadece Python)

Base repository: https://github.com/uguryuzgec/Neuro-Fuzzy-Learning-Lab (commit de790a3).

## Çalıştırma

    python python/run_course.py --stage 3
    python python/run_course.py --stage 0 --datasets energy_heating wine
    python python/test_course.py
    python python/test_workflow.py

## Eklenen veya değiştirilenler

- optimizers.py: `optimizer_bpbo`, `_bpbo_move`; GA, PSO ve BPBO için ortak stagnation durdurma koşulu.
- course_core.py: iç içe geçmiş (center, sigma) adayı; standartlaştırılmış eğitim verisi üzerinde
  center için [min, max], sigma için [0.01, (max-min)/2] sınırları (ANFIS tarafından da kullanılır);
  popülasyon 30, en fazla 3000 değerlendirme, 20 iterasyon boyunca iyileşme 1e-5 değerinden küçükse durma,
  Pi = 0.7; makro precision ve recall.
- run_course.py, plots.py: 3. aşamada (stage 3) FNN-BPBO ve yeni metrikler.
- student_example.py, test_course.py, test_workflow.py: güncellendi.
- Yeni dosyalar: BPBO_IMPLEMENTASYON.md, third_party/BPBO_LICENSE.txt, .gitignore.

Sonuç parametreleri (consequents), sırt düzenli en küçük kareler (ridge-regularized least squares, lambda = 1e-4) ile çözülecek şekilde ayarlandı.
Octave/MATLAB dosyaları değiştirilmedi.

## BPBO referans

Ghasemi et al. (2025), Evolutionary Intelligence 18:88, https://doi.org/10.1007/s12065-025-01052-8
`optimizer_bpbo` yazarların "BPBO.m" Matlab kodunun Python uyarlamasıdır:
https://www.mathworks.com/matlabcentral/fileexchange/181639-birds-of-prey-based-optimization-bpbo
Lisansı third_party/BPBO_LICENSE.txt dosyasına eklenmiştir.

## BPBO.m ile farkları

- Başlangıç popülasyonu (GA ve PSO ile paylaşılan) ANFIS başlangıç değerlerini içeriyor.
- Yalnızca iterasyon sayısına göre değil, sabit değerlendirme bütçesinde veya durgunluk durumunda da durma şartı eklendi.
- Rastgele sayılar NumPy'den üretilmekte; bu nedenle çalışmalar MATLAB ile sayısal olarak birebir eşleşmez.
