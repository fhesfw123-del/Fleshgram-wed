import re, pathlib
p = pathlib.Path('src/helpers/themeController.ts'); s = p.read_text()
m = re.search(r"  night: \{.*?\n  \},\n  tinted", s, re.S)
new = """  night: {
    'primary-color': '#8a4fff',
    'message-out-primary-color': '#8a4fff',
    'message-background-color': '#15111f',
    'surface-color': '#0b0b0f',
    'danger-color': '#ff595a',
    'primary-text-color': '#ffffff',
    'secondary-text-color': '#9a97a8',
    'saved-color': '#8a4fff',
    'green-color': '#5CC85E',
    'background-color': '#000000',
    'body-background-color': '#000000',
    'border-color': '#000000',
    'secondary-color': '#6f6b80',
    'input-search-background-color': '#14121b',
    'reaction-paid-outside-background-color': '#D3720A33',
    'reaction-paid-outside-color': '#FFD738',
    'reaction-paid-outside-chosen-background-color': '#D3720A'
  },
  tinted"""
assert m
p.write_text(s[:m.start()] + new + s[m.end():])
st = pathlib.Path('src/config/state.ts'); t = st.read_text()
t = t.replace("accent_color: 0x8774E1,\n    message_colors: [0x8774E1]", "accent_color: 0x8a4fff,\n    message_colors: [0x8a4fff]")
t = t.replace("background_color: 0xfec496,\n        second_background_color: 0xdd6cb9,\n        third_background_color: 0x962fbf,\n        fourth_background_color: 0x4f5bd5",
              "background_color: 0x000000,\n        second_background_color: 0x1a0d33,\n        third_background_color: 0x000000,\n        fourth_background_color: 0x2a1459")
st.write_text(t)
b = pathlib.Path('src/scss/base.scss')
b.write_text(b.read_text() + """
// Fleshgram: чёрно-фиолетовая тема, чёрный экран входа
html.night body, html.night #auth-pages, html.night .whole {
  background: #000 !important;
}
""")
