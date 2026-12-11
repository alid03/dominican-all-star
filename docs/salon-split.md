# Salon split (Dec 2026)

The owner wants the barbershop and the hair salon on separate websites. This site is now
**barbershop only**. Everything salon-related was taken off the page, but nothing was deleted
from the repo, so the salon site can be built from it.

## What was removed from the page
- Landing split with "Barbershop / Hair Salon" entry cards
- Salon intro (logo, description, service tags)
- Salon gallery (`assets/images/IMG_1466.JPG` … `IMG_1488.JPG`)
- Salon price list (Hair, Color, Treatment, Extensions), also in `assets/images/price-list-salon.pdf`
- Salon hours (Mon–Thu 10am–7pm · Fri–Sat 9am–9pm · Sun 10am–7pm) and phone (770) 421-8380
- Salon Instagram link (@allstardominicanhairsalon)

## What stayed
- One line in the Visit section pointing to the salon next door with its phone number.
  Swap it for a link once the salon site has a URL.

## Salon assets still in the repo
`assets/images/salon-logo.png`, `hair-salon-*.png`, `IMG_14xx.JPG`, `price-list-salon.pdf`.

# Spanish page
`es/index.html` is generated. After editing `index.html`, update `tools/es.json` if you added
text with a `data-i18n` key, then run `python3 tools/build_es.py` and commit both files.
