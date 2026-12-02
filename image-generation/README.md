# image-generation

How the AI stand-in photos were made. Reference only. **Read `docs/06-IMAGE-PROVENANCE.md` first.**

- `*_prompt.txt` : the prompts (one per image). `make_*_prompts.py` write them; `make_*_slides.py` size the pictures to 1400x1750 and draw the callouts in HTML.
- `gemini.py` : calls Google's Gemini 3 Pro Image. The API key is read from `~/.gemini_api_key` (a file on the user's own machine); **no key is in this package**.
- `refs/` : reference photos passed with the prompts: real product photos from the live site (`*_live_*`, `bra_*`, `nip_*`, `bunny_*`, `lace_*`, `tape_rolls.jpg`, `gymkit_live/`, `shorts_live/`) and the approved model reference of each product family (`*_model_A.jpg`).
- `spend.log` : every call and its cost (Rs 12 each; blocked calls are logged but not billed).
- `old/` : earlier card photos.
- The original PNG outputs (about 324 MB) are not included.
