# Face comparison demo with Python and Flask

This local teaching project compares an uploaded photo with reference photos you supply. It displays the closest folder label if the distance falls below a fixed threshold. The repository includes no reference photos or criminal records.

**Responsible use** — A label is chosen by whoever creates the folder. A match cannot verify identity, criminal history or wrongdoing. Do not use this demo for surveillance, policing, access control or decisions about people.

## Set up a local demo

Use a private machine with Git and Python 3. The app imports Flask and `face_recognition`, which uses dlib. The current code does not directly import OpenCV or use a database server. Dependency versions are unpinned. If pip needs to compile dlib, install CMake and a C++ compiler for your platform.

```sh
git clone https://github.com/Masood358/Criminal-Face-Recognition-System-using-Python-OpenCV-and-Flask.git
cd Criminal-Face-Recognition-System-using-Python-OpenCV-and-Flask
python -m venv .venv
```

Activate the environment with `.\.venv\Scripts\Activate.ps1` in Windows PowerShell or `source .venv/bin/activate` on macOS/Linux. Use `python3` above if needed.

Run these commands from the repository root. The two HTML files ship in the root, so copy them into Flask's template directory before starting.

```sh
python -m pip install Flask face_recognition
python -c "from pathlib import Path; import shutil; [Path(p).mkdir(parents=True, exist_ok=True) for p in ('templates', 'static', 'dataset/sample_a')]; shutil.copy('index.html', 'templates/'); shutil.copy('result.html', 'templates/')"
```

## Try a comparison

1. Place a clear, single-face photo such as `reference.jpg` in `dataset/sample_a/`. Prefer synthetic images or use your own photos. Each subfolder name becomes a possible result label.
2. Run `python -m flask --app app run --host 127.0.0.1 --no-debug`. This avoids the debug mode enabled by running `app.py` directly.
3. Open [the local upload page](http://127.0.0.1:5000/). Choose a second photo with a unique, simple filename such as `test01.jpg` and submit it.
4. Review the image and result. Try a photo with no face to check the detection message. Stop the server with Ctrl+C and restart after changing reference photos because the app caches face encodings in memory.

## How to read the result

On the first upload, [the comparison module](face_recognition_module.py) converts the first detected face in each usable reference image into a list of numbers called an encoding. It compares the first face in the upload with every stored encoding and selects the smallest distance.

| Result | Meaning |
| --- | --- |
| Match Found | The nearest reference has a distance strictly below 0.6. The label comes from its folder. |
| Unknown Person | The nearest distance is 0.6 or higher. A person in the reference set can still get this result. |
| No face detected | The detector found no face in the upload. |
| Error | Processing failed. Check that the upload is readable and at least one reference contains a detectable face. |

**The displayed “Confidence” is not a probability.** The code calculates `(1 - distance) * 100`. A distance of 0.40 displays 60%. That does not mean there is a 60% chance the label is correct.

## Known limitations

- False matches and missed matches are possible. Lighting, pose, blur and reference selection can change the result. The repository provides no accuracy benchmarks or evaluation across demographic groups.
- Group photos are ambiguous because only the first detected face is used. There is no liveness check.
- Unreadable reference files and photos without detectable faces are silently skipped. An empty reference set can cause an error. A missing `dataset/` folder can cause the upload request to fail.

## Privacy and cleanup

- Obtain informed permission from everyone pictured before using real photos. Explain the comparison, who can see the files, how long you will keep them and how to withdraw consent. Avoid scraped photos and real names in labels or filenames.
- Keep the server local and use trusted files only. [The upload handler](app.py) saves the supplied filename directly under the web-accessible `static/` directory without authentication or filename sanitization. Reusing a name can overwrite a file. Closing the browser leaves uploads on disk.
- Keep `dataset/`, `static/` and `.venv/` out of Git. Check staged files before committing. Avoid sharing screenshots containing faces or labels.
- After testing or if consent is withdrawn, stop the server to clear cached encodings. Delete the relevant uploads from `static/`, references from `dataset/` and any copies you control. The app has no automatic cleanup.
