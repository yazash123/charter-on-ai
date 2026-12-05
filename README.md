# The People's Charter on AI

The results page for the second sitting of the House of the People, in Manchester on 27–29 November 2026: after almost 4,000 collective hours of deliberation, 85 members chosen by democratic lottery decided what Britain and Northern Ireland should do about AI.

A single self-contained page (`index.html`) with its fonts in `fonts/` and the hall photograph in `img/`. All paths are relative, so it runs from any static host.

## Embedding

Served via GitHub Pages at `https://yazash123.github.io/charter-on-ai/`. To embed it on houseofthepeople.uk, paste this into a Webflow Embed element:

```html
<div class="charter-ai-embed" style="padding-top:80px">
  <iframe id="charter-ai" src="https://yazash123.github.io/charter-on-ai/"
          title="The People's Charter on AI"
          style="display:block; width:100%; height:calc(100vh - 80px); border:0;"></iframe>
</div>
<script>
(function () {
  var f = document.getElementById('charter-ai'), nav = document.querySelector('.navbar');
  function fit() {
    var h = nav ? nav.getBoundingClientRect().height : 80;
    f.parentNode.style.paddingTop = h + 'px';
    f.style.height = (window.innerHeight - h) + 'px';
  }
  fit(); window.addEventListener('resize', fit);
})();
</script>
```

The site's navbar is fixed to the top (80px on desktop). The snippet sizes the frame to exactly fill the screen under it, measuring the navbar so it stays right on phones too. If the embed isn't the first thing on the page, remove the `padding-top` (both in the `style` and the line in the script) so it doesn't leave a gap.

The page scrolls inside its own frame (the banners travel sideways as you scroll); once it reaches the end, scrolling carries on down the host page.

## Text version for search engines

An iframe's contents count as another site, so Google and scrapers don't read them as part of houseofthepeople.uk. `text-version.html` holds every proposal, result and percentage as plain HTML inside a collapsible `<details>` block. Paste it into a Code Embed (or a Rich Text element) on the same Webflow page as the iframe. It is under 18,000 characters, well within Webflow's 50,000 limit.

`webflow-embed.html` is the whole thing as one Code Embed (about 20,000 characters): the iframe, then the text version styled to match (charcoal strip, the site's own Adelphe and Poppins), then the navbar fit script. That is the one to paste.

Both are separate copies of the page's words: after changing the page, regenerate them with

```
python3 tools/build_text_version.py index.html text-version.html
```

## Editing

The wording's Edit button only appears when the page is open as a Claude artifact. To change the copy here, edit `index.html` directly, or edit the artifact and re-export it to this repo.
