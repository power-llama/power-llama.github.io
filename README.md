# Website of Power Llama

Sources of <https://power-llama.github.io/>, the site of
[Power Llama](https://github.com/power-llama/power-llama), made with [Hugo](https://gohugo.io).

```bash
hugo server
```

## Files

| | |
| --- | --- |
| `content/<lang>/` | the pages, and the manual in `manual/`. The texts of the home page, the features and the skins are at the top of their files |
| `i18n/<lang>.toml` | the words of the layouts |
| `data/` | the last release, the beta or release candidate that follows it, and the list of the plugins, written by `tools/update.py` |
| `shots/shots.toml` | how each picture is taken: settings, steps, positions |
| `shots/themes/` | themes of the modern view that only the manual shows. `{{< theme ocean >}}` writes the description of one in a page |
| `assets/shots/<lang>/` | the pictures, written by `tools/shots.py` |
| `themes/power-llama/` | the look, with two skins: that of the program, and Llamelody. The colors are at the top of `assets/css/style.css` |

The font and the pompoms are the pixels of the skins: `tools/art.py` draws them.

## Links

- `[text](/manual/plugins#midi)` leads to a page by its file. A page that does not exist stops the build.
- `![Caption](menu)` shows the picture `menu`, in the language of the page.
- **Install** opens `power-llama://install?url=...`
  ([power-llama#187](https://github.com/power-llama/power-llama/issues/187)). Only the versions of the program that
  know these links answer; a normal download stays beside it.

A new official plugin appears by itself, as the page reads the catalog of the program. Its picture and its link to the
manual are at the top of `plugins.md`. A new skin is a few lines at the top of `skins.md`, under `skins`,
and a new theme of the modern view under `themes`.

The pages say by themselves that the modern view needs the test version, until the stable one is 1.0.0
(`layouts/partials/needs-test.html`, to remove then).

## Pictures

They are taken by a script, in every language of the program, on a screen of its own (Linux):

```bash
tools/shots.py take                         # all of them: about ten minutes
tools/shots.py take menu playlist --lang fr
tools/shots.py check                        # pages, shots.toml and pictures agree
```

The help of the script says what it needs. After a change of the interface, take the pictures again, and look at them. If
something moved, correct its position in `shots.toml`, once for all the languages.

## Languages

The site has the languages of the program. The English pages are the source: change them first, then the others.

```bash
tools/translations.py        # same titles, pictures, links, tables, and the names of buttons that the program shows
```

It also runs at each push, without the names of the buttons: these need `power-llama` and
[i18n](https://github.com/power-llama/i18n) beside this repository. The addresses of the pages are the same in all languages, after
`/fr/`, `/de/`...

To add one:

1. `hugo.toml`: a block `[languages.xx]`, with the code of the program (`zh-Hans`...).
2. `i18n/xx.toml`, and `content/xx/` with the same names of files. Keep the anchors (`{#midi}`) as they are. In `plugins.md`,
   `description` gives the texts of the plugins that do not have this language.
3. `tools/shots.py take --lang xx`.

The font of the titles has the letters of Western Europe (`tools/art.py`). The others are drawn with that of the system.

## Publication

Each push to `main` publishes the site (`.github/workflows/site.yml`). It is also published each night, to follow the
releases and the plugins, and on demand from the Actions tab. GitHub stops the nightly run after 60 days without any
change in the repository, and says so by mail: a click starts it again.

In the settings of the repository, **Pages** must have **GitHub Actions** as its source.

## License

[MIT](LICENSE)
