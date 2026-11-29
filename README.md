# Google AI Educator Series

Follow-along site for Google AI Educator Series workshops, delivered by Happy2Host Education.

Live site: https://techntel4u.github.io/Google-Educator-Series/ (short link: https://bit.ly/ges-cpd)

## Pages

- `index.html` is the home page, built around the six badges and a badge tracker
- `workshops.html` lists the workshops
- `workshops/*.html` has one page per workshop, with Follow along, Badge to claim and Keep exploring tabs
- `prompt-builder.html` is the Build your own interactive tool page

## Editing

You can edit any HTML file directly. To change workshop content in one place instead, edit `_build/content.py` and run:

```
python3 _build/gen.py
```

Brand colours are CSS variables at the top of `css/style.css`. Badge ticks are stored in each visitor's browser only.
