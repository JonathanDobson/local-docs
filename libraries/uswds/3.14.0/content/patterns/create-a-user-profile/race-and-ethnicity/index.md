---
source: https://designsystem.digital.gov/patterns/create-a-user-profile/race-and-ethnicity/
title: "Race and ethnicity"
---

# Race and ethnicity

The race and ethnicity pattern allows users to provide race and ethnicity information in the most accurate and respectful manner possible. Race and ethnicity are often integral to an individual’s sense of self, but they are complex topics; there is no generally accepted agreement that race is a real, biological attribute. Race and ethnicity can, however, be helpful information in assessing the civil rights impact of programs and services, and this data is sometimes a required reporting element.

## About this pattern

### Background

While there isn’t a generally accepted definition for race, the Census Bureau describes the [race categories included in census questionnaires](https://www.census.gov/topics/population/race/about.html) as reflecting “a social definition … not an attempt to define race biologically, anthropologically, or genetically.”

The Office of Management and Budget (OMB) requires that five minimum categories of race and ethnicity are tracked when the data will be used for statistical, administrative, or compliance purposes: American Indian or Alaska Native, Asian, Black or African American, Native Hawaiian or Other Pacific Islander, and White.

OMB requires only two categories for data on ethnicity: Hispanic or Latino, and Not Hispanic or Latino.

[OMB’s Standards for Maintaining, Collecting, and Presenting Federal Data on Race and Ethnicity (9/30/2016)](https://www.federalregister.gov/documents/2016/09/30/2016-23672/standards-for-maintaining-collecting-and-presenting-federal-data-on-race-and-ethnicity#p-27) actually encourage the collection of detailed race and ethnicity information provided it can be aggregated into their minimum categories. The challenge comes in ensuring that the people answering race and ethnicity questions see themselves in the provided choices. Increasingly, Americans do not. This has led the U.S. Census Bureau to conduct extensive research into alternative ways to collect information on race and ethnicity. This research suggests that a combined race and ethnicity question with detailed checkboxes and the ability to provide additional detail is the optimal way to improve the collection of race and ethnicity data.

### What problem does this solve?

Race and ethnicity can be challenging information for a user to provide, especially when choices are limited or do not align with how an individual self-identifies. Collecting race and ethnicity information can help illuminate issues of equity and disparities in incarceration rates, income, housing, employment, health care, education, and more. Respect for individual dignity should guide the methods for collecting data on race and ethnicity.

### When to use this pattern

Follow this pattern when asking for a user’s race and ethnicity as part of your service or program. Only ask for this information if you need it.

### What’s the solution?

Allow selection of more than one race and acknowledge people with multiple racial backgrounds. Provide direction on how to complete the form, for example, “Select one or more” or “Select all that apply” explanatory text. Whenever possible, allow respondents to self-identify their ethnicity through an open-ended text entry field.

## Guidance

### What to do

- Do explain why race and ethnicity information is being collected, and how this information will be used.
- Do ask for race and ethnicity as a [two-part question as currently required by OMB](https://www.govinfo.gov/content/pkg/FR-1997-10-30/pdf/97-28653.pdf).
- Do allow users to select more than one race and ethnicity.
- Do allow an open-ended text entry field when ethnicity information is requested and use hint text to communicate that more than one ethnicity can be provided.
- Do include the ability to opt out of providing this information.
- Do consider gender-neutral options when listing ethnicities. As an example, Latino encompasses both Hispanic and Latin-American ethnicities but has an implied masculine gender. Consider using `Hispanic` or `Latin American` instead. Gender-neutral options like `Latinx` have grown in use and adoption within the federal government, but this recommendation may change over time.

### What not to do

- Do not restrict choices to a single race or ethnicity.
- Do not use a single question to capture both race and ethnicity information. While the questions should be asked together, they should not be combined.
- Do not require the user to answer. Provide an option like “Prefer not to say.”
- Do not capture race or ethnicity information for operational or generalization purposes. For example, understanding that a majority of your webinar attendees self-identify as Hispanic does not mean that Hispanic people enjoy webinars.

#### Race and Ethnicity

##### Race

```html
<h4 class="site-preview-heading">Race and Ethnicity</h4>
<h5>Race</h5>
<form class="usa-form usa-form--large">
  <fieldset class="usa-fieldset">
    <legend class="usa-legend">Which of the following race classifications best describe you?</legend>
    <div class="usa-hint">Select all that apply. For example, "Black or African American" and "White"</div>
    <div class="usa-checkbox">
      <input class="usa-checkbox__input" id="american-indian-or-alaska-native" type="checkbox"
        name="american-indian-or-alaska-native" value="american-indian-or-alaska-native" />
      <label class="usa-checkbox__label" for="american-indian-or-alaska-native">American Indian or Alaska Native</label>
    </div>
    <div class="usa-checkbox">
      <input class="usa-checkbox__input" id="asian" type="checkbox" name="asian"
        value="asian" />
      <label class="usa-checkbox__label" for="asian">Asian</label>
    </div>
    <div class="usa-checkbox">
      <input class="usa-checkbox__input" id="black-or-african-american" type="checkbox" name="black-or-african-american"
        value="black-or-african-american" />
      <label class="usa-checkbox__label" for="black-or-african-american">Black or African American</label>
    </div>
    <div class="usa-checkbox">
      <input class="usa-checkbox__input" id="middle-eastern-or-north-african" type="checkbox"
        name="middle-eastern-or-north-african" value="middle-eastern-or-north-african" />
      <label class="usa-checkbox__label" for="middle-eastern-or-north-african">Middle Eastern or North African</label>
    </div>
    <div class="usa-checkbox">
      <input class="usa-checkbox__input" id="hawaiian-or-pacific-islander" type="checkbox" name="hawaiian-or-pacific-islander"
        value="hispanic-or-latinx" />
      <label class="usa-checkbox__label" for="hawaiian-or-pacific-islander">Native Hawaiian or other Pacific Islander</label>
    </div>
    <div class="usa-checkbox">
      <input class="usa-checkbox__input" id="white" type="checkbox" name="white"
        value="white" />
      <label class="usa-checkbox__label" for="white">White</label>
    </div>
    <div class="usa-checkbox">
      <input class="usa-checkbox__input" id="some-other-race" type="checkbox" name="some-other-race"
        value="some-other-race" />
      <label class="usa-checkbox__label" for="some-other-race">Some other race</label>
    </div>
    <h5>Ethnicity</h5>
    <label class="usa-label" for="ethnic-identity">I identify my ethnicity as:</label>
    <div class="usa-hint" id="eiHint">You may report more than one ethnicity. For example, "Hmong and Italian"</div>
    <input class="usa-input usa-input--xl" id="ethnic-identity" name="ethnic-identity" aria-describedby="eiHint">
    <div class="usa-checkbox">
      <input class="usa-checkbox__input" id="prefer-not-to-answer" type="checkbox" name="refer-not-to-answer"
        value="prefer-not-to-answer" />
      <label class="usa-checkbox__label" for="prefer-not-to-answer">Prefer not to share my race and ethnicity</label>
    </div>
  </fieldset>
</form>
```

```html
<h4 class="site-preview-heading">Race and Ethnicity</h4>
<h5>Race</h5>
<form class="usa-form usa-form--large">
  <fieldset class="usa-fieldset">
    <legend class="usa-legend">Which of the following race classifications best describe you?</legend>
    <div class="usa-hint">Select all that apply. For example, "Black or African American" and "White"</div>
    <div class="usa-checkbox">
      <input class="usa-checkbox__input" id="american-indian-or-alaska-native" type="checkbox"
        name="american-indian-or-alaska-native" value="american-indian-or-alaska-native" />
      <label class="usa-checkbox__label" for="american-indian-or-alaska-native">American Indian or Alaska Native</label>
    </div>
    <div class="usa-checkbox">
      <input class="usa-checkbox__input" id="asian" type="checkbox" name="asian"
        value="asian" />
      <label class="usa-checkbox__label" for="asian">Asian</label>
    </div>
    <div class="usa-checkbox">
      <input class="usa-checkbox__input" id="black-or-african-american" type="checkbox" name="black-or-african-american"
        value="black-or-african-american" />
      <label class="usa-checkbox__label" for="black-or-african-american">Black or African American</label>
    </div>
    <div class="usa-checkbox">
      <input class="usa-checkbox__input" id="middle-eastern-or-north-african" type="checkbox"
        name="middle-eastern-or-north-african" value="middle-eastern-or-north-african" />
      <label class="usa-checkbox__label" for="middle-eastern-or-north-african">Middle Eastern or North African</label>
    </div>
    <div class="usa-checkbox">
      <input class="usa-checkbox__input" id="hawaiian-or-pacific-islander" type="checkbox" name="hawaiian-or-pacific-islander"
        value="hispanic-or-latinx" />
      <label class="usa-checkbox__label" for="hawaiian-or-pacific-islander">Native Hawaiian or other Pacific Islander</label>
    </div>
    <div class="usa-checkbox">
      <input class="usa-checkbox__input" id="white" type="checkbox" name="white"
        value="white" />
      <label class="usa-checkbox__label" for="white">White</label>
    </div>
    <div class="usa-checkbox">
      <input class="usa-checkbox__input" id="some-other-race" type="checkbox" name="some-other-race"
        value="some-other-race" />
      <label class="usa-checkbox__label" for="some-other-race">Some other race</label>
    </div>
    <h5>Ethnicity</h5>
    <label class="usa-label" for="ethnic-identity">I identify my ethnicity as:</label>
    <div class="usa-hint" id="eiHint">You may report more than one ethnicity. For example, "Hmong and Italian"</div>
    <input class="usa-input usa-input--xl" id="ethnic-identity" name="ethnic-identity" aria-describedby="eiHint">
    <div class="usa-checkbox">
      <input class="usa-checkbox__input" id="prefer-not-to-answer" type="checkbox" name="refer-not-to-answer"
        value="prefer-not-to-answer" />
      <label class="usa-checkbox__label" for="prefer-not-to-answer">Prefer not to share my race and ethnicity</label>
    </div>
  </fieldset>
</form>
```

### Considerations

- **Confirm you need this information.** As with all personal information, consider whether you need to collect it at all. Clearly explain the reason for asking for the information and what will be done to secure the user’s privacy.
- **If you don’t need a controlled vocabulary.** If you don’t need to restrict the list of races and ethnicities to a specified data collection requirement, consider allowing for user self-identification with an open-ended text field. Users should also have the ability to opt out of providing this information.
- **If the information being collected is intended to be used for statistical, administrative, or compliance purposes.** If the intent of your data collection requires race and ethnicity to be mapped to a fixed minimum set of categories, refer to OMB’s [Standards for Maintaining, Collecting, and Presenting Federal Data on Race and Ethnicity (9/30/2016)](https://www.federalregister.gov/documents/2016/09/30/2016-23672/standards-for-maintaining-collecting-and-presenting-federal-data-on-race-and-ethnicity#p-27), which encourages the collection of detailed race and ethnicity information provided it can be aggregated into the minimum categories.
- **If you are collecting information on a family.** Do not assume that partners or dependents of the person completing the form will identify as the same race or ethnicity.
- **If you will be displaying race and/or ethnicity in a list.** Always treat racial and ethnic groups as proper nouns and capitalize them. Consider the order list items appear to avoid the perception of bias or favoritism.

### Usability guidance

- **If you’re only collecting information on race.** Do allow users to select all races that apply with clear hint text, for example, “Select all that apply”.
- **If you’re collecting race and ethnicity information.** Strongly consider using checkboxes for race combined with an open-ended text input for ethnicity self-identification. Do allow users to select all races that apply, and multiple ethnicities, with clear hint text, for example, “Select all that apply” and “You may report more than one ethnicity”.
- **Do allow users to opt out of providing race and ethnicity information** with a “Prefer not to answer” option.
- **OMB’s minimum categories for race:**
  - American Indian or Alaska Native
  - Asian
  - Black or African American
  - Native Hawaiian or Other Pacific Islander
  - White

### Accessibility

- **Follow input guidance.** These text fields should follow the accessibility [guidelines for all text inputs](/components/text-input/).
- **Use a fieldset and legend for a checkbox group.** Surround a related set of checkboxes with a `<fieldset>`. The `<legend>` provides context for the grouping. Don’t use fieldset and legend for a single check.
- **These custom checkboxes are accessible.** The custom checkbox component is accessible to screen readers because the default checkbox is moved off-screen with `position: absolute; left: -999em`.
- **Use a semantic tag.** The checkbox should have a semantic tag for the `id` attribute, and its corresponding label should have the same value in its `for` attribute.
- **Customization.** As you customize, make sure you follow [accessibility guidelines for form templates](/templates/form-templates/) and the [accessibility guidelines for form controls](/components/form/).

## Related components, patterns, and templates

- [Checkbox](/components/checkbox/) component
- [Text input](/components/text-input/) component

## References

- 2010 Census race and Hispanic origin alternative questionnaire experiment. (February 28, 2013) Retrieved on July 15, 2022, from <https://www.census.gov/programs-surveys/decennial-census/decade/2010/program-management/cpex/2010-cpex-211.html>
- 2015 National content test race and ethnicity analysis report. (February 28, 2017) Retrieved on July 15, 2022, from <https://www2.census.gov/programs-surveys/decennial/2020/program-management/final-analysis-reports/2015nct-race-ethnicity-analysis.pdf>
- About the topic of race. (n.d.) Retrieved on July 15, 2022, from <https://www.census.gov/topics/population/race/about.html>
- Collecting and tabulating ethnicity and race response in the 2020 Census. (February 2020) Retrieved on July 16, 2022, from <https://www2.census.gov/about/training-workshops/2020/2020-02-19-pop-presentation.pdf>
- Content research. (n.d.) Retrieved on July 15, 2022, from <https://www.census.gov/programs-surveys/decennial-census/decade/2020/planning-management/plan/content-research.html>
- Improvements to the 2020 Census race and Hispanic origin question designs, data processing, and coding procedures. (August 3, 2021) Retrieved on November 4, 2022, from <https://www.census.gov/newsroom/blogs/random-samplings/2021/08/improvements-to-2020-census-race-hispanic-origin-question-designs.html>
- Latinx identity in design, tech, and government. (October 14, 2022) Retrieved on November 1, 2022, from `https://digital.gov/2022/10/14/latinx-identity-in-design-tech-and-government/` [This link is no longer active. [Archived copy of digital.gov](https://web.archive.org/web/20250127210539/https://digital.gov/2022/10/14/latinx-identity-in-design-tech-and-government/)]
- Research to improve data on race and ethnicity. (n.d.) Retrieved on July 15, 2022, from <https://www.census.gov/about/our-research/race-ethnicity.html>
- Revisions to the standards for the classification of federal data on race and ethnicity. (October 30, 1997) Retrieved on July 15, 2022, from <https://www.govinfo.gov/content/pkg/FR-1997-10-30/pdf/97-28653.pdf>
- Standards for maintaining, collecting, and presenting federal data on race and ethnicity. (September 30, 2016) Retrieved July 15, 2022, from <https://www.federalregister.gov/documents/2016/09/30/2016-23672/standards-for-maintaining-collecting-and-presenting-federal-data-on-race-and-ethnicity>
- Who is Hispanic? (September 15, 2022) Retrieved November 4, 2022, from <https://www.pewresearch.org/fact-tank/2022/09/15/who-is-hispanic/>

## Disclaimer

Links to nongovernment sources are made for educational or source citation purposes only, and do not represent an endorsement of the organizations by the General Services Administration. The General Services Administration does not assume any responsibility for the content, operation, or policies of other entities’ websites.

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2025-01-30 | N/A |  | No | **Replaced dead hyperlink with archived copy.** Replaced “Latinx identity in design, tech, and government” link with plain text and a link to the archived page on archive.org. More information: [uswds-site#3088](https://github.com/uswds/uswds-site/pull/3088) |
| 2022-11-16 | N/A | - Guidance | No | **Updated preview to remove ethnicity from race question.** We removed `Hispanic, Latinx, or Spanish` from the Race question so we don’t combine race and ethnicity in the same question, per current OMB requirements. Updated references to this preview. More information: [uswds-site#1906](https://github.com/uswds/uswds-site/pull/1906) |
| 2022-11-16 | N/A | - Guidance | No | **Updated guidance to clarify race and ethnicity question format and requirements.** Added link to guidance on asking for race and ethnicity as a two-part question as currently required by OMB. Removed suggested link to working group considering a combined question. Removed list of combined race and ethnicity categories tested in the 2020 Census to prevent confusion. More information: [uswds-site#1906](https://github.com/uswds/uswds-site/pull/1906) |
| 2022-11-14 | [3.3.0](https://github.com/uswds/uswds/releases/tag/v3.3.0) | - Guidance | No | **Pattern published.** |
