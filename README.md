# The People's Charter on AI

The results page for the House of the People's Manchester sitting (29 November 2026): 80 members, 40 proposals, voted on after almost 4,000 collective hours of deliberation.

A single self-contained page (`index.html`) with its fonts in `fonts/` and the hall photograph in `img/`. All paths are relative, so it runs from any static host.

## Embedding

Served via GitHub Pages at `https://yazash123.github.io/charter-on-ai/`. To embed it on houseofthepeople.uk:

```html
<iframe src="https://yazash123.github.io/charter-on-ai/"
        title="The People's Charter on AI"
        style="width:100%; height:100vh; border:0; display:block;"
        loading="lazy"></iframe>
```

The page scrolls inside its own frame (the banners travel sideways as you scroll), so give the iframe a full screen of height. Linking straight to the page is the alternative if the nested scroll feels awkward on a host page.

## Editing

The wording's Edit button only appears when the page is open as a Claude artifact. To change the copy here, edit `index.html` directly, or edit the artifact and re-export it to this repo.
