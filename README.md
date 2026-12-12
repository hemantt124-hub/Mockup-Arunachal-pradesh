# Arunachal Pradesh, Uncovered: microsite

A static website in plain HTML, CSS and JavaScript. It needs no build tools or server code, so it runs on GitHub Pages as it is.

## Pages

| File | Page |
|---|---|
| `index.html` | Home: hero, the split section (Choose Your Frontier / Everything Between You and the Frontier), The Story teaser, The History Trail playlist, Watch the Series, closing |
| `plan.html` | Plan Your Journey: Inner Line Permit, Getting There, Where to Stay, When to Go, Know Before You Go, Plan With a Local |
| `circuits.html` | The Circuits: all six circuits |
| `history-trail.html` | The History Trail detail page |
| `story.html` | The Story |
| `watch.html` | Watch the Series |
| `discover.html` | Discover More |
| `contact.html` | Contact / Trip Concierge |

## The split section on the home page

Right after the hero, the screen splits in two: **Choose Your Frontier** on the left and **Everything Between You and the Frontier** on the right.

- Clicking one side makes it expand across the screen. The other side shrinks to a thin tab, and that section's content opens below.
- Clicking the thin tab switches to the other side.
- **Close** returns to the 50/50 split.
- The hero buttons and the links `index.html#circuits` and `index.html#plan` open a side directly.

## Photos

The site uses the client photos in `assets/images/` (PNG originals, left untouched). Compressed JPG copies for the web are in `images/` (about 4 MB in total against 55 MB for the PNGs).

The `LOCAL` list in `_src/build.py` sets which photo appears in each spot. To change a photo, either:

- **Replace the file:** save a new image in `images/` under the same name, or
- **Repoint the spot:** edit the `LOCAL` list and run `python3 _src/build.py`.

Each spot also has a free Unsplash stock photo (`data-stock`) as a backup. It is used only if the local file is missing.

| Client photo | Used for |
|---|---|
| musician-mountains | Home hero, local guide card |
| snow-peaks | Choose Your Frontier panel, playlist chapter, Watch the Series, Story hero |
| travellers-mountains | Everything Between You and the Frontier panel, closing, guide card |
| mist-mountains | The History Trail (card, playlist, detail hero) |
| forest-aerial | The Wild Frontier, Story |
| mountain-home | The Kingdom Route, stays |
| river-aerial | The Adventure Ride, What You'll Feel |
| dancers | The Living Culture Circuit, episode thumbnail, Story |
| valley-aerial | The Mystery Trail, maps, Watch the Series |
| hat-badge, children-festival, women-market, local-guide | Story, guides, concierge |
| garden-house, oranges-window | Where to Stay |
| orange-market, orange-baskets, orchard, orange-grove | Discover More, episode thumbnails |

Recommended sizes: 2400px wide for full-screen images (hero, fork, closing) and 1200px wide for cards. Compress them first, for example with squoosh.app.

- **Hero video:** in `index.html`, uncomment the `<video>` line under the hero and add `videos/hero.mp4`.
- **Logo:** replace the text `LOGO` inside each `<a class="logo-slot">` with `<img src="images/logo.svg" alt="">`.
- **Episode and archive embeds:** paste the embed code where the HTML comment says so in `watch.html` and `discover.html`.
- **Contact form:** set the form's `action` in `contact.html` to your form service (for example Formspree) before going live.

## Publishing on GitHub Pages

1. Create a new repository on GitHub, for example `arunachal-pradesh`.
2. Upload everything in this folder to the repository: on the repository page, choose **Add file > Upload files**, drag the files and folders in, then **Commit changes**.
3. Open **Settings > Pages**.
4. Under **Build and deployment**, set **Source** to **Deploy from a branch**, choose branch `main` and folder `/ (root)`, then **Save**.
5. After a minute or two the site is live at `https://<your-username>.github.io/arunachal-pradesh/`.

All links in the site are relative, so they work under that sub-path and on a custom domain.

## Editing

- **Copy:** edit the HTML files directly.
- **Colours and fonts:** the variables at the top of `css/style.css`.
- **Interactions:** `js/main.js`.

### The `_src` folder (optional)

The `_src` folder holds each page's content plus a small script, `build.py`, that adds the shared header and footer to every page. To change the header or footer on all pages at once, edit `_src/build.py` and run:

```
python3 _src/build.py
```

The script rebuilds every HTML page from `_src`, which overwrites direct edits to those HTML files. Edit one way or the other, not both. If you won't use it, you can delete `_src`.

## Important

The supplied source images visibly contain creator/subscription watermarks in some frames. They are preserved rather than digitally removed or altered.
