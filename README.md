# SALİMCAN KAYA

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

## BPBO Nasıl Çalışır?

`30` avcı kuşlu bir sürü olduğunu varsayalım. Her bir kuş, bulanık küme **merkezleri ve genişliklerinden** oluşan eksiksiz bir aday çözümü temsil eder. En düşük hataya sahip olan kuş **av (_prey_)** konumundadır.

Her iterasyonda her kuş, dört davranıştan birini olasılığına göre seçerek yeni bir konum dener:

| Hareket Türü                                | Olasılık | Temel Mantık                                                |
| ------------------------------------------- | -------- | ----------------------------------------------------------- |
| **Bireysel avlanma** (_Individual hunting_) | `%35`    | Kendi konumu ile avın konumunu birleştirerek ilerler        |
| **Grup avlanması** (_Group hunting_)        | `%17,5`  | Sürünün ortalama konumundan yola çıkıp ava göre yönlenir    |
| **Rekabet** (_Competition_)                 | `%17,5`  | "En kötü" kuşla aradaki farkı kullanarak konumunu günceller |
| **Yer değiştirme** (_Relocation_)           | `%30`    | Arama uzayını keşfetmek için rastgele bir adım atar         |

### Örnek Hesaplama (Bireysel Avlanma)

- Kuşun mevcut konumu: `2`
- Avın (_prey_) konumu: `5`
- Rastgele çarpan: `0,5`
- Katsayı (`K`): `1`

Bireysel avlanma formülüyle yeni konum şöyle hesaplanır:

$$2 + 0{,}5 \times (5 - 2) = 3{,}5$$

> **Kabul kuralı:** Kuş, önerilen yeni konumu **yalnızca doğrulama hatası daha düşükse** kabul eder; aksi halde eski konumunda kalır.
