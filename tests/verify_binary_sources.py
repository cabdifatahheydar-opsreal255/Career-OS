from pathlib import Path
import hashlib
import sys

ROOT = Path(__file__).resolve().parents[1]

EXPECTED = {
    "reference_documents/Transferable-Skills-and-Action-Words.pdf": (62746, "7230e1ba21b1f11afa18e969164a74c923a10511f8062fc5283bd424bf6a7d52"),
    "reference_documents/Harvard_RESUMES_and_COVER_LETTERS_OFFICE.pdf": (1095074, "9f293bc2c3c86f4cf0f9c0e104b6d3f36508d8f435ac2ca4d7b95a4a70ac1aee"),
    "reference_documents/CV eksempler ENG Experienced A4 0924.pdf": (226587, "3d6f47f29b1fd487dc38cf906ff94ef9613f8c050157a30b4caaafba713987da"),
    "reference_documents/cambridgecvsandapplications.pdf": (14306942, "f0d44bb992efc61d9bce157cfa0efbae1e1133d414ee1e210a62f1596651160c"),
    "reference_documents/2024-gsas-cvs-and-cover-letters.pdf": (4656411, "ffaecb327ddad4ec7cfeaa2d6ee3f332379b9280ee768db51dfc2f49d5fb2c4e"),
    "templates/cv/source-files/07_JAT_AWC_CV TEMPLATE.pdf": (416543, "99e94308c5c6e8e2fcbdc09e1344c01225c16d8de79159e72007bd13ba5a0bf7"),
    "templates/cv/source-files/Accessible-MCS-Resume-Template-Bullet-Points.docx": (3455094, "a9c8ee615634755e69fd771a80664961d85c22c9f2153b3049884924f04e5e45"),
    "templates/cv/source-files/Blue and White Modern Professional Corporate Resume_20261006_201019_0000.pdf": (45548, "c62eb96a19527ef07f161dde6aa2b0cc0643a694528b8ccc527a709de2887cc7"),
    "templates/cv/source-files/CV Français professionnel Minimaliste moderne et élégant Beige blanc_20261006_200959_0000.pdf": (221593, "00e10b76efb0b07425ba6019e4aa7b4ecb6355abed8fab694b9012fb0151714b"),
    "templates/cv/source-files/Dark Grey and White Simple Clean ATS Resume CV Document_20261006_201046_0000.pdf": (88082, "4b2531ae7f64c94b951809f2d5a767c80f7ebf8594b648b4855b901bfcce064e"),
    "templates/cv/source-files/Minimalist White and Grey Professional Resume_20261006_201412_0000.pdf": (91360, "d893e1b6375482e71e4633aac99109e0242f81ca780a63bda80fab5eb2ab8967"),
    "templates/cv/source-files/Modern Professional Designer Resume_20261006_200508_0000.pdf": (76194, "4fb85e49c1f201f36d156706345b1c9972d85ac5869036a656dfa2e6843f54c6"),
    "templates/cv/references/63b38b5bac64075a73572db872f29878.jpg": (192411, "65d68c61243e6da83c4091b6af9802770dfedda6ccece39a677e97e81bb451d7"),
    "templates/cv/references/709326fd91731aa29ef82cc78ddd64ee.jpg": (222495, "a9065dc2eeaa8f45bddd4f63d271c75c67699c2c426a53abb8ccf4ca57f38d63"),
}

missing = []
failed = []
passed = []

for rel, (expected_size, expected_sha) in EXPECTED.items():
    path = ROOT / rel
    if not path.is_file():
        missing.append(rel)
        continue

    size = path.stat().st_size
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    sha = h.hexdigest()

    if size != expected_size or sha != expected_sha:
        failed.append((rel, size, sha, expected_size, expected_sha))
    else:
        passed.append(rel)

print(f"verified: {len(passed)}/{len(EXPECTED)}")
for rel in passed:
    print(f"PASS {rel}")

for rel in missing:
    print(f"PENDING {rel}")

for rel, size, sha, expected_size, expected_sha in failed:
    print(f"FAIL {rel}")
    print(f"  size: {size} expected {expected_size}")
    print(f"  sha256: {sha}")
    print(f"  expected: {expected_sha}")

if failed:
    raise SystemExit(1)

if "--require-all" in sys.argv and missing:
    raise SystemExit(2)

if missing:
    print(f"Source migration incomplete: {len(missing)} file(s) pending.")
else:
    print("Source migration complete: all binary references verified.")
