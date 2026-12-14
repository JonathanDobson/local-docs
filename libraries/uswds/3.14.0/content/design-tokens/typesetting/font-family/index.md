---
source: https://designsystem.digital.gov/design-tokens/typesetting/font-family/
title: "Font family"
---

# Font family

USWDS font family tokens allow designers and developers to set font family either by the type of font or the role the font plays in the design.

Please see the [Typesetting](/design-tokens/typesetting) section for more about font size normalization and how USWDS uses `size` and `family` tokens for typesetting.

## Available fonts

The following fonts have normalization metadata in USWDS, and are available to settings variables as tokens:

| Token | Value |
| --- | --- |

| `'georgia'` | "Georgia", "Cambria", "Times New Roman", "Times", serif |

| `'helvetica'` | "Helvetica Neue", "Helvetica", "Roboto", "Arial", sans-serif |

| `'merriweather'` | "Merriweather Web", "Georgia", "Cambria", "Times New Roman", "Times", serif |

| `'open-sans'` | "Open Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol" |

| `'public-sans'` | "Public Sans Web", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol" |

| `'roboto-mono'` | "Roboto Mono Web", "Roboto Mono Web", "Bitstream Vera Sans Mono", "Consolas", "Courier", monospace |

| `'source-sans-pro'` | "Source Sans Pro", "Helvetica Neue", "Helvetica", "Roboto", "Arial", sans-serif |

| `'system'` | -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol" |

| `'tahoma'` | "Tahoma", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol" |

| `'verdana'` | "Verdana", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol" |

## Type-based tokens

Type based tokens set the font family value based on the *type* of the requested font: **icon**, **language**, **monospaced**, **sans-serif**, **serif**, and **condensed** families.

| Token | Default | Settings variable |
| --- | --- | --- |

| `'cond'` | false | $theme-font-type-cond |

| `'icon'` | false | $theme-font-type-icon |

| `'lang'` | false | $theme-font-type-lang |

| `'mono'` | 'roboto-mono' | $theme-font-type-mono |

| `'sans'` | 'source-sans-pro' | $theme-font-type-sans |

| `'serif'` | 'merriweather' | $theme-font-type-serif |

## Role-based tokens

Role-based tokens set the font family value based on the *role* the face plays in the project: **heading**, **body**, **ui**, **code**, and **alternate**.

| Token | Default | Settings variable |
| --- | --- | --- |

| `'alt'` | 'serif' | $theme-font-role-alt |

| `'body'` | 'sans' | $theme-font-role-body |

| `'code'` | 'mono' | $theme-font-role-code |

| `'heading'` | 'serif' | $theme-font-role-heading |

| `'ui'` | 'sans' | $theme-font-role-ui |

## Customizing family tokens

Customize the values of [type](#type-based-tokens) and [role](#role-based-tokens) family tokens with available [font](#available-fonts) tokens in your project’s [settings configuration](/documentation/settings/).

**First, use [font](#available-fonts) tokens to define the [$theme-font-type-](/documentation/settings/#typography-settings) settings variables.** These settings define the value of the [type](#type-based-tokens) family tokens. Set any unused types to `false`.

```
@use "uswds-core" with (
  $theme-font-type-cond:   false,
  $theme-font-type-icon:   false,
  $theme-font-type-lang:   false,
  $theme-font-type-mono:   'roboto-mono',
  $theme-font-type-sans:   'source-sans-pro',
  $theme-font-type-serif:  'merriweather',
);
```

**Then use the [type](#type-based-tokens) tokens you just set to define the [$theme-font-role-](/documentation/settings/#typography-settings) settings variables.** These settings define the value of the [role](#role-based-tokens) family tokens. Set any unused types to `false`.

```
@use "uswds-core" with (
  $theme-font-role-ui:       'sans',
  $theme-font-role-heading:  'serif',
  $theme-font-role-body:     'sans',
  $theme-font-role-code:     'mono',
  $theme-font-role-alt:      'serif',
);
```

## Using family tokens

Your context and coding style determine how you access USWDS family tokens in code.

Context

Usage

Example

function

family([family](/design-tokens/typesetting/font-family/))

font-family: family(`'body'`);

mixin  
font-family

u-font-family([family](/design-tokens/typesetting/font-family/))

@include u-font-family(`'sans'`)

mixin  
font-family  
font-size

u-font([family](/design-tokens/typesetting/font-family/), [size](/design-tokens/typesetting/font-size/))

@include u-font(`'body'`, `'2xl'`)

setting

[family](/design-tokens/typesetting/font-family/)

$theme-prose-font-family: `'body'`;

utility  
font-family

.font-family-[family](/design-tokens/typesetting/font-family/)

.font-family-`body`

utility  
font-family  
font-size

.font-[family](/design-tokens/typesetting/font-family/)-[size](/design-tokens/typesetting/font-size/)

.font-`body`-`2xl`

## Adding fonts to USWDS

If you need to use a font that isn’t included in [USWDS Available Fonts](#available-fonts), you can add a new font to your USWDS project. There are two typical scenarios for this:

1. [Adding a font from a hosting service](#adding-a-font-from-a-hosting-service)
2. [Adding a self-hosted font](#adding-a-self-hosted-font)

### Adding a font from a hosting service

If you’re importing a font from an open source font web directory, the steps will generally look like this:

1. In your HTML files, add a reference to the JavaScript and/or CSS files provided by the font hosting service.
2. In your [settings configuration](/documentation/settings/#configuring-custom-uswds-settings), tell `$theme-typeface-tokens` to create a new typeface token. In the code example, we are creating a new typeface token for `Lato`:

   ```
    $theme-typeface-tokens: (
      "lato": (
        "display-name": "Lato Web",  // or other font
        "cap-height": 364px,         // the default, leave it for now
        "stack": "Helvetica, Arial, sans-serif", // or whatever stack you want
      ),
    ),
   ```
3. Then tell `$theme-font-type-[font type]` to use the new typeface token in your theme. In this example, we are associating `Lato` with the `sans` font type.

   ```
    $theme-font-type-sans: "lato",
   ```
4. It works! Now everything that uses the `sans` token will use the custom `Lato` font stack. The CSS will now include something like this:

   ```
    font-family: "Lato Web", Helvetica, Arial, sans-serif;
   ```

### Adding a self-hosted font

If you want to add a font that will be hosted in your project, you’ll need to:

1. Copy font files into your fonts directory
2. Configure `$theme-font-[font type]-custom-src` to:
   1. Tell the system where to find your font files
   2. Specify which font weights you want the system to use
   3. Declare the file name for each font weight

   In the code example, we tell the Design System to look in the `lato` font directory to create `@font-face` rules for the following font files: `Lato-Regular.ttf`, `Lato-Bold.ttf`,`Lato-Italic.ttf`, and `Lato-BoldItalic.ttf`.

   ```
    $theme-font-serif-custom-src: (
      dir: "lato", // the name of your font family directory
      roman: (
        100: false,
        200: false,
        300: false,
        400: "Lato-Regular", // the font file name, without the extension
        500: false,
        600: false,
        700: "Lato-Bold",
        800: false,
        900: false,
      ),
      italic: (
        100: false,
        200: false,
        300: false,
        400: "Lato-Bold",
        500: false,
        600: false,
        700: "Lato-BoldItalic",
        800: false,
        900: false,
      ),
    ),
   ```
3. In your [settings configuration](/documentation/settings/#configuring-custom-uswds-settings), tell `$theme-typeface-tokens` to create a new typeface token. In the code example, we are creating a new typeface token for `Lato`:

   ```
    $theme-typeface-tokens: (
      "lato": (
        "display-name": "Lato Web",  // or other font
        "cap-height": 364px,         // the default, leave it for now
        "stack": "Helvetica, Arial, sans-serif", // or whatever stack you want
      ),
    ),
   ```
4. Then tell `$theme-font-type-[font type]` to use the new typeface token in your theme. In this example, we are associating `Lato` with the `sans` font type.

   ```
    $theme-font-type-sans: "lato",
   ```
5. It works! Now everything that uses the `sans` token will use the custom `Lato` font stack. The CSS will now include something like this:

   ```
    font-family: "Lato Web", Helvetica, Arial, sans-serif;
   ```

**Note:** It is possible to add **custom font metadata** in your USWDS settings. See the inline documentation in [\_settings-typography.scss](https://github.com/uswds/uswds/blob/develop/packages/uswds-core/src/styles/settings/_settings-typography.scss) for more details.

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2024-05-15 | N/A | - Guidance | No | **Updated settings configuration code example.** More information: [uswds-site#2379](https://github.com/uswds/uswds-site/pull/2379) |
| 2022-01-18 | N/A | - Guidance | No | **Added instructions for adding custom fonts to USWDS.** More information: [uswds-site#1905](https://github.com/uswds/uswds-site/pull/1905) |
| 2021-03-17 | [2.11.0](https://github.com/uswds/uswds/releases/tag/v2.11.0) | - Styles | No | **Added default font stacks.** More information: [uswds#4084](https://github.com/uswds/uswds/pull/4084) |
