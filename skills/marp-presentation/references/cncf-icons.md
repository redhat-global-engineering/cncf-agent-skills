# CNCF Icons and Assets

Official CNCF icons, logos, and visual assets for presentations.

## Icon Library

**Google Drive Folder:** [CNCF Icons Library](https://drive.google.com/drive/folders/1dhMcuxzcQ9oc-vRwKpOcgLWZsifegy6W)

This folder contains specialized images, icons, and graphics for CNCF presentations.

## Using Icons in Marp Presentations

### Download Icons First

1. Browse the [icons folder](https://drive.google.com/drive/folders/1dhMcuxzcQ9oc-vRwKpOcgLWZsifegy6W)
2. Download icons you need
3. Place them in your presentation directory (e.g., `images/icons/`)

### Reference in Markdown

```markdown
## Slide with Icon

![Icon description](images/icons/icon-name.png)

Your content here.
```

### Inline Icons

For inline icons in text:

```markdown
<img src="images/icons/checkmark.png" width="24" height="24" style="display: inline; vertical-align: middle;"> Task completed
```

## Official CNCF Artwork

For logos and official artwork, use the CNCF artwork repository:

**GitHub:** https://github.com/cncf/artwork

### Available Assets

- CNCF logos (horizontal, stacked, icon)
- Project logos (Kubernetes, Prometheus, etc.)
- Color variations (color, black, white)
- File formats (SVG, PNG, PDF)

### Downloading Logos

```bash
# Clone the artwork repo
git clone https://github.com/cncf/artwork.git

# CNCF logos location
cd artwork/other/cncf/

# Project logos location
cd artwork/projects/
```

## Adding Logos to Presentations

### Header Logo (CNCF)

```markdown
---
marp: true
theme: cncf-slides
header: '![CNCF Logo](images/cncf-logo-horizontal.png)'
---
```

### Slide with Logo

```markdown
## Partnership Announcement

<div style="display: flex; align-items: center; gap: 2em;">
<img src="images/cncf-logo.png" width="200">
<img src="images/partner-logo.png" width="200">
</div>

Joint initiative details...
```

## Best Practices

1. **Use SVG when possible** - Better quality at all sizes
2. **Optimize PNG files** - Keep file sizes reasonable
3. **Consistent sizing** - Use same dimensions for similar icons
4. **Accessibility** - Always include alt text
5. **Licensing** - CNCF logos follow brand guidelines

## Icon Attribution

When using custom icons not from CNCF:

```markdown
<small>Icons: [Source name](https://source-url.com)</small>
```

## Resources

- **Icons Library:** https://drive.google.com/drive/folders/1dhMcuxzcQ9oc-vRwKpOcgLWZsifegy6W
- **CNCF Artwork:** https://github.com/cncf/artwork
- **Brand Guidelines:** https://www.cncf.io/brand-guidelines/
- **Usage Questions:** cncf-marketing@lists.cncf.io
