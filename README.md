# baybe-project

A Bulgarian Christmas-market date invitation, personalized for БебЦе! The entry
point is [`index.html`](index.html) at the project root. Photos remain in
[`design/build-a-complete-funny-romantic-interactive-single-page/assets/`](design/build-a-complete-funny-romantic-interactive-single-page/assets/).
CSS and JavaScript are inline; no build, install, backend, or external fonts are
required. Reply choices stay in the current tab; the copy button copies a reply
for you to send yourself.

Run locally from this directory:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Open <http://127.0.0.1:8000/>. Add `#yes` to preview the accepted invitation.
Check all four photos (three before Yes, one after), try the playful No button,
then Yes, choose food and a day, add a note, and copy the reply. Paste it into a
text editor to check it. “Отначало” resets the invitation.

The same files support a GitHub Pages repository URL such as
`https://<owner>.github.io/baybe-project/`: all photo URLs are relative to the
entry document and navigation uses local fragments. Any static hosting setup
should serve the repository root, including the `design/` assets directory.
There is no build output directory. To simulate a repository subpath locally,
serve the parent directory and open `/<project-directory>/`.

Run the resource and entry-point regression checks with Python's standard library:

```sh
python3 -B -m unittest discover -s tests -v
```
