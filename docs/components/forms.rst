Forms
#####

Mautic subscribers use Forms for lead generation and data collection. With Mautic Forms, marketers can convert anonymous web visitors to known Contacts and build a Contact's profile with progressive profiling. The more data you can gather without appearing intrusive or annoying, the more effective your personalization strategy.

.. vale off

Creating a new Form
*******************

.. vale on

To create a new Form, go to **Components > Forms** and click **New**.

.. note::
    All Forms in Mautic can trigger Campaigns and have access to the full range of Form actions. You can use Forms as a Contact source in Campaigns to trigger workflows when Contacts submit them.

The following fields are available:

- **Category** - Assign a Category to help you organize your Forms.

- **Published** - Whether the Form is available for use - published - or not available - unpublished. Unpublished Forms won't be visible when you've added the Form using JavaScript. If you used the manual method to copy and paste the Form HTML, the Form remains visible but visitors **won't** be able to submit it - an error message prevents them from submitting if they try to submit an unpublished Form.

- **Publish at (date/time)** - This allows you to define the date and time at which this Form is available for submissions.

- **Unpublish at (date/time)** - This allows you to define the date and time at which this Form ceases to be available for submissions.

- **Disable search indexing** - If Yes, Mautic prevents search engines from finding and displaying the Form in search results by sending the ``noindex`` http header.

- **Kiosk Mode** - Use this for a Form that several people fill in on the same device at a conference or event. Marketers may refer to this as 'data entry mode'. If you select **Protect visitor privacy**, Mautic doesn't track the people who submit the Form. The Form doesn't set tracking cookies, and Mautic doesn't store the IP address or device of the person submitting it, so the IP address column in the Form's Results stays empty. Mautic also doesn't link a submission to the Contact it tracks on the device. If the Form has no fields mapped to Contact or Company fields, the submission has no Contact, so Mautic skips Form actions that change a Contact and doesn't trigger Campaigns or Point Actions. The default, **Track visitor data**, tracks the people who submit the Form as usual. Mautic handles Form submissions the same way as **Protect visitor privacy** for visitors it doesn't track, such as visitors whose browsers send a ``Sec-GPC: 1`` or ``DNT: 1`` header. See :ref:`Form submissions from visitors Mautic doesn't track<Form submissions from visitors Mautic doesn't track>`.

- **Use Theme style** - If Yes, the Form displays with the styling from either the selected Mautic Theme or the Attributes tab of the Form Fields. When No, the Form adopts the styling of where it's embedded.

- **Theme** - Select a Mautic Theme which has styling for a Form. This dictates the styling of the Form when added to an external website or Application if 'Render style' is Yes.

.. note::
    Not all Themes include Form styling. Check the Features column on your Themes listing in the Theme Manager to see which Themes include styling for Forms.

Advanced options
****************

.. vale off

The 'New Form' or 'Edit Form' page includes an **Advanced options** section where you can configure additional settings.

.. vale on

Submission limits
=================

Submission limits let you restrict how many submissions a Form can accept. This is useful for event registrations with limited capacity, contests with a fixed number of entries, or promotional offers with restricted availability.

To configure a submission limit:

.. vale off

#. On the 'New Form' or 'Edit Form' page, expand the **Advanced options** section at the bottom right.
#. In the **Submissions limit** section, set the following fields:

   * **Maximum submissions** - Enter the maximum number of submissions the Form accepts. Leave blank for unlimited submissions.
   * **Limit reached message** - Enter a custom message to display when the Form reaches its submission limit. If left blank, Mautic displays a default message.

.. image:: images/forms/form_advanced_options.png
   :width: 300
   :alt: Advanced options section in the Form editor showing the Submissions limit settings with Maximum submissions and Limit reached message fields

.. vale on

When a Form reaches its submission limit:

* The Form stops accepting new submissions and displays the configured message.
* The Form owner receives a notification that the Form has reached its limit.
* If you delete submissions - individually or in bulk - and the count drops below the limit, the Form automatically reopens to accept new submissions.

.. note::

   The submission count updates in real time. Deleting submissions reduces the count, potentially reopening a Form that was previously at its limit.

Form submission stats
*********************

The Form detail view shows these submission stats:

.. vale off

* **Total submissions** - the number of results the Form has. Deleting results lowers this number.
* **Associated contacts** - the number of different Contacts linked to the Form's results. Deleting results can lower this number, so it doesn't always include everyone who has submitted the Form.
* **Submissions recorded** - the number of submissions Mautic has recorded for the Form. Deleting results doesn't lower this number.

.. vale on

The **Submissions** chart shows recorded submissions over time and uses the same totals as **Submissions recorded**.

Mautic doesn't add a submission to **Submissions recorded** or the **Submissions** chart when:

* Someone submits the Form from the preview that the **Preview** button opens in Mautic. Mautic treats these as test submissions. Submissions from the Form's public URL, which the iframe embed code loads, still count.
* You've set **Record aggregate analytics** to **No** in the :ref:`Mautic tracking settings`. If you turn the setting back on later, Mautic doesn't add the submissions it received while the setting was off.

When you upgrade Mautic to a version that shows **Submissions recorded**, Mautic starts these totals from the results each Form has at that time. The starting totals include any preview submissions Mautic saved as results before the upgrade.

Mautic still saves these submissions as results and runs the Form actions. The submissions also count toward **Total submissions**, the **Results** column in the Forms list, and the Form's submission limit.

.. vale off

Configuring Forms
*****************

.. vale on

Once you have created a new Form, you have some additional options to set.

Details
=======

.. image:: images/forms/new_form.png
   :width: 600
   :alt: New Form interface at Mautic

The available details fields are:

* **Name** - Title of your Form, including any terms you may want to use to search for the Form.
* **Description** - A description to describe the goal of the Form. It may help to include information such as the location where the Form appears.
* **Successful Submit Action** - Options include:

   .. vale off

   * **Remain at Form** - the Contact stays on the same page and the Form resets, allowing for another submission or continued browsing
   * **Redirect URL** - sends the Contact to a different website or a specific Mautic Landing Page after they click submit
   * **Display message** - shows a confirmation or thank you message on the screen after the Contact submits the Form

   .. vale on

* **Redirect URL/Message** - If you decide to use the **Successful Submit Action** of:

   * **Redirect URL**: paste the URL where you'd like to direct submitters   
   * **Display message**: enter the message to display

  For these options, you can use placeholders to personalize the experience for your Contacts. Mautic automatically replaces these placeholders with specific details when the Contact submits the Form:

  .. vale off

  .. list-table::
   :widths: 25 25 50
   :header-rows: 1

   * - Placeholder
     - Replace with
     - How to find the value
   * - ``{contactfield=ALIAS}``
     - Replace ``ALIAS`` with a value from the Contact's field.
     - Refer to :doc:`/contacts/custom_fields` to find aliases in the Custom Fields.
   * - ``{formfield=ALIAS}``
     - Replace ``ALIAS`` with the Form's **Matching field**.
     - If not set yet, click the pencil icon on the field card to edit it, then select a field from the **Matching field** dropdown menu, under the :ref:`Mapped Field <Mapped field>` tab.
     
       Once updated, in the **Fields** tab, look at the bottom of the field's card. Use the lowercase version of the text shown after **contact:** for ``ALIAS``. For example, use ``timezone`` if the card shows ``contact: Timezone``.
   * - ``{pagelink=ID}``
     - Replace ``ID`` with the ID of a Mautic Landing Page.
     - Go to **Components > Landing Pages** and look at the **ID** column.

.. vale on

Fields
======

To control the maximum number of fields shown on a Form:

- **Maximum fields displayed at a time** - This setting applies progressive profiling across multiple Forms. Select the maximum number of fields to display on a single Form.

To add a new field to your Form:

#. Click the Add a new field dropdown and select the type of field you wish to use. Available fields include:

   - **CAPTCHA** - A basic tool for spam protection requiring the Form submitter to answer a question, or detecting when spambots try to submit data in a hidden CAPTCHA field - sometimes referred to as a honeypot. It's recommended to use some kind of CAPTCHA on every Form. It's also possible to support reCAPTCHA and other tools with third-party Plugins.

   - **Checkbox Group** - This field allows a visitor to select one or more options from a list using checkboxes. This field type can also provide a single checkbox - for example to gain consent to use cookies and send marketing Emails or other messages to the Contact.

   .. note::
      You can associate checkbox group fields with *boolean* and *select - multiple* fields, but not *select* fields.

   - **Date** - This field allows the visitor to select a date with a calendar picker. The formatting of the date applies the default setting in your Configuration.

   - **Date/time** - Similar to the date field, this allows the visitor to select both the date and the time using a calendar picker.

   - **Description** - A basic header field, most often used to provide a visual title for the Form. The header field acts as the field name or label. The description area - accessed under the Properties tab - is a free text WYSIWYG editor, where you can add a description of the Form. By default, the description shows immediately below the header field in paragraph text format.

   - **Email** - This field requires the visitor to provide a valid Email address using the correct syntax expected from an Email address - ``name@domain.com``. It's recommended to have at least one Email field on your Form, as by default the Email field is the default identifier of a Contact in Mautic.

   - **File** - This allows visitors to upload a file on the Form.

   .. warning::
      When using the file upload field there is a limit of 1,000 submissions using the same filename. Note that you can attach the submitted files in the "Send Form result" action.

   - **HTML area** - This field allows marketers to add custom HTML to their Form.

   - **Hidden** - This field won't be visible on the Form, but include default values, saved along with the Form submission, for reporting or internal tagging purposes.

   - **Select: Country** - This populates Mautic's default, non-editable country list. To use a custom list you should make use of the Select field type and manually enter the countries you would like to include.

   - **Page break** - This allows marketers to break up the Form into multiple parts or field groupings.

   - **Number** - This field validates that the entered values are digits. The field allows decimals and negative numbers, but no other non-numerical values - including commas. On a mobile device, the keyboard changes to a number pad when a visitor clicks into this field.

   - **Password** - This allows the visitor to create a password. Use this field if the Form creates an account and Mautic posts the results to another system/Form. You must not save the entered field value to the Contact profile for security reasons.

   - **Phone** - This field maps by default to the Phone field, and validates numbers using the international format for phone numbers. The validation requires a country code - for example +1 for the United States of America or +44 for the United Kingdom).

   - **Radio group** - This field provides a group of single-select options with a radio button, sometimes referred to as an option button group.

   - **Rating** - This field lets visitors give a rating by selecting from a row of symbols, such as stars. Clicking a symbol fills every symbol up to and including it - for example, clicking the fourth star fills stars one through four. Mautic saves the selected number as the submitted value. It's useful for surveys, product reviews, and satisfaction scores.

   - **Select: Single or multiple choices** - This option shows a dropdown list where a visitor may choose one option. This field also allows multiple selections, which changes the display to a box with the options listed. On a mobile device, a single select box shows a dialog box with radio buttons, and with checkboxes for a multi-select field.

   - **Slider** - This field provides an interactive slider control that allows visitors to select a numeric value from a predefined range by dragging a handle along a track. The slider displays the minimum and maximum values at each end and shows the current selected value as the visitor moves the handle.

   - **Social login** - This allows the visitor to connect their Twitter, Facebook or LinkedIn profiles with their Contact record. You must configure the Plugin for the social network before using this field.

   - **Text: Short answer** - This field shows a text box with 255 characters available. Common uses include specifying the visitor's first name, last name, city, and so forth.

   - **Text: Paragraph** - Similar to the text field, but without the 255 character limitation. The text area field has a character limit of 65,535 characters.

   - **URL** - This field validates the entry as being in the expected format for a URL, including ``https://`` or ``http://``

Field options
=============

Based on the field selected, Mautic displays various tabs in the fields editor interface. The available tabs are:

- :ref:`General`
- :ref:`Mapped field`
- :ref:`Validation`
- :ref:`Properties`
- :ref:`Attributes`
- :ref:`Behavior`

General
~~~~~~~

- **Label** - This is the title of your field, telling the visitor what you'd like them to enter in the field. The label shows before the Form Field by default.

- **Show label?** - When No, Mautic won't display the label on the Form.

- **Save result** - When No, Mautic won't save the data entered in the Form to the Form submissions table. When Yes, the submissions  are accessible in the Form submission results. If mapped to a Contact field, Mautic still saves the data to that field.

- **Default value** - This allows the marketer to provide a default value for a field. The default value is useful when setting a value as a hidden field, or when you expect the visitor to enter a certain value. The Contact can change the default value when they complete the Form if the field is visible.

- **Help message** - This allows the marketer to add information for the visitor about what they should enter in the field, or why they should provide the information.

- **Input placeholder** - This allows the marketer to add text within the Form Field, which gives the visitor an idea of what they should enter. The text disappears as soon as they click into the field, whereas default values don't. This can be particularly helpful in prompting the visitor if you require the data in a particular format, for example ``@Twitter`` for a Twitter account, including the ``@`` symbol.

Mapped field
~~~~~~~~~~~~

The mapped field tab allows the marketer to connect a field with an existing Contact or Company field in Mautic. This allows the data from the Form submission to automatically populate into the mapped field. Without the mapping, this information won't save in the Contact profile.

The data type for the Form Field should match the data type of the mapped field. For example, a date/time field should map to a Contact or Company field which uses the date/time field.

Validation
~~~~~~~~~~

The validation tab allows you to set whether the field is mandatory or not. If the field is mandatory and it's not completed by the visitor, the Form displays an error and the visitor sees a message informing them that they must complete the field before submitting the Form.

Switch the slider to ``Yes`` to make the field mandatory.

.. image:: images/forms/form_validation.png
  :width: 600
  :alt: Screenshot showing Form validation

It's also possible to add a validation message specific to this field, giving the visitor a prompt when they submit the Form and haven't included this field.

Properties
~~~~~~~~~~

The properties tab won't show on every field type. Different field types have different associated properties to configure.

CAPTCHA
-------

.. image:: images/forms/captcha_form_properties.png
  :width: 600
  :alt: Screenshot showing CAPTCHA Form properties

With a CAPTCHA field, the answer field should be blank if you are using this as a honeypot to trap spam submissions. This hides the field, and spambots try to populate the field with data.

Mautic recognizes if there's data in a honeypot CAPTCHA field and understands that it can't be a human submitting the Form.

To have a human answer a basic question or statement - for example ``What's 2+2`` or ``Enter 'CAPTCHA' here`` - you would enter the expected input in the answer field, in this case, ``4`` or ``CAPTCHA``.  The field's label should be the question, or you can use the label CAPTCHA and then have the question as the input placeholder.

The custom error message allows you to display something which informs the human if they have entered the wrong information. The default message is ``The answer to "{label}" is incorrect. Please try again``.

Checkbox group, radio group and select
--------------------------------------

.. image:: images/forms/checkbox_field_values.png
  :width: 600
  :alt: Screenshot showing checkbox field values with a mapped Custom Field

With the checkbox, radio box and select fields, the properties tab allows you to choose what should be available for the visitor to select.

If you have mapped the Form Field to a Custom Field in Mautic, there is also the option to use the values provided in the Custom Field rather than listing them separately. This helps to prevent duplication and errors in the Form options.

If you prefer to create your own field options, the ``Optionlist`` allows you to add options with a label and value pair.

The label field controls the display of the field to the visitor completing the Form, and the value field controls the data saved to the database and stored against the Contact record. While they often match this might not always be the case. For example with a GDPR checkbox, the label might be ``Yes I accept that I may receive Email communications from this Company`` whereas the value stored to the database may be ``Yes`` or ``1``.

In select fields, there are two additional settings to allow for setting the Empty Value - which serves the same purpose as the Input Placeholder and isn't saved to the database - and to determine whether to allow multiple values, which changes the field from ``Select`` to ``Select - Multiple``.

Rating
------

The Rating field shows a row of symbols - stars by default - that visitors click to choose a value. Clicking a symbol fills every symbol up to and including it, and Mautic saves the selected number as the submitted value. Use the properties tab to set how many symbols appear and how they look:

- **Number of stars** - The number of symbols the visitor can choose from, between 1 and 10. The default is 5.
- **Rating symbol** - The symbol to display. Choose from a star, an alternate star, an asterisk, a square, a sparkle, a heart, a circle, or a diamond. The default is a filled star.
- **Selected star color** - The color of the symbols up to and including the visitor's selection. The default is ``#f5b301``.
- **Base star color** - The color of the unselected symbols. The default is ``#cccccc``.

The Rating field doesn't have a 'Default value' setting on the General tab.

Description area
----------------

Use the text entry field in the properties tab of the Description field to enter the information you would like to show with the Form - for example why the visitor should complete the Form. Often this information might display on the website, but you can also include it in the Form itself with this field.

File
----

.. image:: images/forms/form_file_upload.png
  :width: 600
  :alt: Screenshot showing file upload properties

When uploading a file within a Form there are several options under the properties tab:

- Allowed file extensions: it's possible to set the file extensions permitted by providing a comma separated list.
- Maximum file size: the maximum size of attachment - also limited by server settings.
- Public accessible link to download: can you access the file via a public link?
- Set as Contact profile image: set the image uploaded to be their Contact avatar

Attributes
~~~~~~~~~~

   Attributes are CSS tags which change the styling of a particular Form.

.. note::
   Setting the Render Style to No on the Form means that Mautic ignores the styling in these fields.

.. image:: images/forms/checkbox_group_attributes.png
  :width: 600
  :alt: Screenshot showing the attributes for a checkbox group

- **Field HTML name**: this is the machine name of the field, populated automatically from the label. You can customise this field if the label is long. You reference this field is when connecting Mautic Forms to other Forms, or when using the Self-hosted function to manually add the Form to your website or app.
- **Label attributes**: this field changes the way the label text appears. You should use the format ``style="attribute: descriptor"`` to change the style. For example, to change the label to red, use ``style="color: red"`` or ``style="color: #ff0000"``.
- **Input attributes**: changes the way any text inside the Form Field appears. This applies to the input placeholder text, text entered by the visitor submitting the Form, and the options for the select fields when Allow Multiple is Yes - including List - Country.
- **Field container attributes**: this changes the Form Field. Use this to change the size of the box, fill color, rounded edges, or any other properties of the actual field.
- **Radio/Check box label attributes**: similar to input attributes, when available this field allows you to customize the way that radio buttons and checkboxes appear.

Behavior
~~~~~~~~

Text
----

The Behavior tab helps marketers to improve the experience for the visitor completing the Form. It also helps marketers implement progressive profiling, to gather more data from the Contact which helps in optimized personalization.

.. vale off

- **Show when value exists**: if Mautic knows the Contact and they're tracked, when a value exists for a field Mautic hides the field when this setting is No. This prevents the Contact answering the same question multiple times. You may want to display the field even if it's already known when you want to ensure you have the most up to date information about the Contact.
- **Show after X submissions**: this allows the marketer to show certain fields only when the Contact has submitted the Form a specified number of times. Enter a value between ``1`` and ``200``.  When left undefined, the field shows every time the Contact views the Form. The goal is to minimize the number of fields shown to the Contact, so it's recommended to hide fields if it's not necessary to verify the values.
- **Auto-fill data**: this allows you to pre-populate Contact data with known Contacts where the information exists in the Contact profile. Auto-fill works with Mautic Landing Pages, and data won't pre-populate when placing the Form anywhere else. Even if you're hiding this field, you may wish to turn on auto-fill to ensure saving of the information with the Form submission. This per-field option appears in the Behavior tab, and takes effect, only when you turn on the global 'Enable form field auto-fill from contact data' setting in :ref:`Form settings`. When that global setting is off, Mautic hides this option and doesn't auto-fill the field.
- **Read only**: activate this setting to lock auto-filled fields with existing Contact information, preventing any edits by Contacts. This ensures that the data submitted with the Form remains accurate and consistent, especially for critical details like Email addresses. Enable this option together with Auto-fill data to stop Contacts from changing essential information during Form submission.

.. vale on

Field order
-----------

To change the order of fields on your Form:

#. Click the field you would like to move
#. Drag the field to a new location

.. vale off

Progressive profiling
*********************
.. vale on

Progressive profiling is a powerful feature used to reduce the length of Forms by hiding all the fields that are already known. This prevents your Contacts from feeling overwhelmed by massive Forms and even reduces the time it takes to fill out a Form if fields are already known to your Mautic instance and thus hidden for the Contact.

Configuration of progressive profiling
======================================

There are two ways to configure a Form Field to only display when the asked values are unknown.

First, choose the Form that you want to use for progressive profiling. Go to the Form Fields and open the field configuration of the field you want to use for progressive profiling. Change to the Behavior tab. Here, you can configure the behavior of the fields.

.. note::
  It's always recommended to use the Email field, even if it's already known, because Mautic uses the Email as a unique identifier for Contacts. Additionally, ensure the submit button field is always visible. Otherwise, the Contact can't submit the Form.

1. **Show when value exists**:
if set to 'No,' Mautic checks whether the value for this field exists in the database or if a previous Form submission provided it. If found, Mautic won't display the field in the Form. If set to 'Yes,' Mautic displays the field regardless of the existence of a value in the field. The default configuration for this option is 'Yes'.

2. **Display field only after X submissions**:
if you have a Form that you'd like to use multiple times, with more fields appearing the more times a Contact fills it out, while still using only a single Form, the option 'Display field only after X submissions' is what you're looking for. As the name suggests, the field appears only after the Form has received X submissions. This feature pairs well with the ability to hide fields if the value is already known.

For example, on the first time of completing the Form, it asks for the Email, first, and last name of a Contact. When the Contact fills out the Form a second time, it hides the first and last name fields, and instead, it prompts the Contact to fill in their Company and phone.

.. vale off

Limits of Progressive Profiling
===============================
.. vale on

**The search history limit**

Mautic Forms which don't use progressive profiling are as fast as they can be. The HTML of the Form renders once, gets stored, and Mautic uses this "cached" HTML  for the next Form load. When turning on progressive profiling for any of the Form Fields, the Form HTML might be different for each Contact. It can even change for each Contact after each submission. The impact of this is that you can't use Form-caching, and the Form load time is slower for a progressive profiling Form.

Mautic imposed a limit of 200 submissions from which it searches for existing Form values. This limit aims to prevent possible long Form loading times or hitting the server time or memory limits when a Contact has several thousand Form submissions. Exceeding this limit might cause Mautic to display/hide the wrong fields for a Contact.

**The embed type limit**

Progressive Profiling Forms don't function if you embed your Form as static HTML. However, they work on Form preview, Form public pages, Forms embedded via JS, and Forms embedded via iframes.

**The kiosk mode limit**

When you switch the Form to Kiosk Mode, Mautic turns off the Progressive Profiling features. In Kiosk Mode, the Form doesn't track the device submitting it, so Mautic doesn't merge a submission into the Contact it tracks on that device. If a submitted unique identifier, such as an Email address, matches an existing Contact, Mautic updates that Contact. Otherwise, it creates a new Contact.

Form actions
************

You may want to trigger certain actions to happen immediately after Form submission - this is what Form actions are for. This might include communications with the Contact, tracking, internal notifications, or other Contact management tasks.

- **Add to Company's Score**: if a Contact associated with a Company record in Mautic has submitted the Form, you can add or subtract Points to the Company's overall score. Company scoring in Mautic doesn't aggregate Points for all its associated Contacts. Any actions that you want to contribute to a Company's score must be explicitly set. Negative numbers are valid if you want to subtract from a Company's score based on a Contact submitting a Form. If the Contact isn't tracked and the Form doesn't include a field mapped to Company or Company Name - on the Company object - the Company has no Points awarded.

.. image:: images/forms/add_to_company_score.png
  :width: 600
  :alt: Screenshot showing the add to Company score Form action.

- **Adjust Contact's Points**: this action allows you to add, subtract, multiply or divide a Contact's score. Select the operator and the amount to change the Points by - for example: add 10, subtract 5, multiply by 3, divide by 2. If the Form is collecting information which doesn't identify the Contact, Mautic saves the Points to the anonymous Contact record. If that anonymous Contact record converts to or merges with a know Contact record based on some identifying event such as a Form submission, the Points stay with the Contact.

.. image:: images/forms/adjust_contact_points.png
  :width: 600
  :alt: Screenshot showing the adjust Contact score Form action.

- **Modify Contact's Segments**: this action allows you to change a Contact's Segment membership when they submit a Form. Type in the name of the Segment to add the Contact to or remove the Contact from. You can use both fields at the same time, and can include multiple Segments in either or both fields.

Dynamic Segments based on filters update based on information in the Contact record automatically - you don't need add them to the Segment in a Form action.

Typically you would use a Form action to populate static Segments - Segments which don't have any filters set. An example of when you might want to remove a Contact from a Segment in a Form action is for an event registration. You can build a filter-based Segment for the invitation Campaign, but once the Contact submits the registration Form you remove them from that Segment and added to a Segment for event attendees, so that they don't receive any more invitation Emails.

.. image:: images/forms/modify_contact_segments.png
  :width: 600
  :alt: Screenshot showing the modify Contact's Segments Form action.

- **Modify Contact's Tags**: if you use Tags in Mautic, you might want to add or remove Tags from a Contact following a Form submission. To add or remove a Tag you have used before, select the Tag from the list displayed when clicking into the field. To find a Tag, start to type the name in the box. To add a new Tag, type the full name and press Enter on your keyboard to save the Tag.

.. image:: images/forms/modify_contact_tags.png
  :width: 600
  :alt: Screenshot showing the modify Contact's Tags Form action.

- **Record UTM Tags**: if the page your Form is on has UTM tags, whether it's a Mautic Landing Page or an external website, Mautic can record those UTM Tags and save them to the Contact record for reporting. This is useful if you want to run Reports on where your new Contacts and Form submissions are originating from.

.. image:: images/forms/record_utm_tags.png
  :width: 600
  :alt: Screenshot showing the record UTM Tags Form action.

.. vale off

- **Remove Contact from Do Not Contact list**: this Form action allows you to remove a Contact from the Do Not Contact list when they submit a Form. Use this if a Contact has at some time unsubscribed from your Email list, and by filling out the Form, are giving you permission to Email them again.

.. image:: images/forms/remove_from_dnc.png
  :width: 600
  :alt: Screenshot showing the remove from Do Not Contact list Form action.

.. vale on

- **Download an Asset**: this option triggers an immediate download of the selected file when the Contact submits the Form. If you use Categories to organize your Assets, you can elect to have them download the most recently published Asset in a selected Category. If you prefer, you can link to a specific Asset.

.. image:: images/forms/download_an_asset.png
  :width: 600
  :alt: Screenshot showing the download an Asset Form action.

- **POST results to another Form**: use this option to connect your Mautic Form with some other Form. You may have Forms in other tools which you use for tracking and reporting, or back-end Forms triggering software instance creation.

Enter the URL where the Form should post to, and Email address/s for anyone who should receive error notifications. If the Form you are posting to is behind a firewall, also enter the authorization header. If the field aliases - machine names - for any fields don't match, enter the alias the other Form uses for any fields on the Mautic Form.

.. image:: images/forms/post_form_to_another_form.png
  :width: 600
  :alt: Screenshot showing the post to another Form action.

- **Push Contact to Integration**: once a Contact submits the Form, you may need to push them into another piece of software you are using for Contact management - such as a CRM. Ensure that the Plugin you want to use to push the Contacts is already configured and published, then select it in the dropdown field.

.. image:: images/forms/push_to_integration.png
  :width: 600
  :alt: Screenshot showing the push to Integration Form action.

- **Send Email to Contact**: to directly Email the Contact after they submit the Form, use this option. Select a Template Email from the list, or click New Email to build a new one. After selecting an Email, you can also make edits to the Email in a popup window and preview the Email.

.. image:: images/forms/send_email_to_contact.png
  :width: 600
  :alt: Screenshot showing the send Email to User Form action.

- **Send Email to User**: to Email an internal User of Mautic after a Contact submits a Form. Select the Mautic User from the dropdown. Similar to the Send Email to Contact option, select the Template Email or create a new one. Mautic replaces any tokens in the display with the data from the Contact, not the User.

.. image:: images/forms/send_email_to_user.png
  :width: 600
  :alt: Screenshot showing the send Email to User Form action.

- **Send Form results**: this feature is commonly used for the purposes of a notification when a Contact submits a Form. It can also send a notification to the Contact of the data provided. Be sure to customize the subject line to state which Form the submission relates to. The Reply to Contact option sets the ``reply-to`` address to the Contact's address, so that if the notification is sent to your team, replying will go to the Contact automatically.

.. vale off

If you have Contact owners set in Mautic, the **Send to owner** option sends the notification directly to the Contact's owner. You can also turn on **Send to contact** to send a copy of the Email to the Contact.

.. vale on

.. vale off

Mautic requires the **To** field, so you can't save the action without an address in it. Use the **To**, **CC**, and **BCC** fields to set who receives the notification. To send to more than one address in any of these fields, separate the Email addresses with a comma.

.. vale on

You can style the message itself as you like, and you can click to insert the submitted values from the Form using tokens. You must add the fields to the Form before creating the action. If adding new fields after creating the Form action, edit the Form action and add the new tokens to the Email.

.. image:: images/forms/send_form_results.png
  :width: 600
  :alt: Screenshot showing the send Form results action.

.. vale off

Finding Forms with Form actions
===============================

.. vale on

To review which Forms change Contacts or send notifications when someone submits them, filter the Forms list to Forms with Form actions.

#. Go to **Components > Forms**.
#. Click the **Quick filters** funnel icon next to the search box. The **Others** group contains **With actions**.
#. Select **With actions** and click **Apply selected**.

   .. image:: images/forms/forms_quick_filters_with_actions.png
      :width: 600
      :alt: Forms list with the Quick filters panel open, and the Quick filters icon, the With actions option, and the Apply selected button highlighted

   Mautic adds the ``has:actions`` search filter to the search box and lists only Forms with at least one Form action.

   .. image:: images/forms/forms_list_has_actions_filter.png
      :width: 600
      :alt: Forms list with has:actions in the search box, listing only the two Forms that have Form actions

You can also type ``has:actions`` in the search box and combine it with other search filters. For the other Forms search filters, such as ``is:expired``, ``is:pending``, and ``has:results``, see :ref:`Forms search filters <Forms search filters>`.

.. vale off

Adding Forms to Pages
*********************

.. vale on

There are several ways to add your Mautic Forms to Landing Pages or Websites.

.. note::

   If you add a Form to a website outside your Mautic instance, add the website's domain to **Valid Domains** in the :ref:`CORS settings <CORS Settings>`. After a submission, Mautic checks the return URL, which is usually the address where the visitor filled in the Form. Mautic only sends the Contact back to that URL when it's a relative URL, a URL on your Mautic site, or a URL on a domain listed in **Valid Domains**, even if you set **Restrict Domains** to **No**. Otherwise, Mautic ignores the return URL, so the submission records only the referrer URL from the visitor's browser. If Mautic ignores the return URL, the Form's **Successful Submit Action** is **Remain at Form**, and the Form submits without Mautic's JavaScript, Mautic shows a 'Thank you!' message in Mautic instead of returning the Contact to your website. This doesn't affect the **Redirect URL** action, which always sends the Contact to the URL you set.

.. vale off

Shortcodes
==========

.. vale on

When working with Mautic Landing Pages or common Content Management Systems (CMS) including **Drupal**, **Joomla!** or **WordPress**, you can use a shortcode. In each case, replace ``ID#`` with the Mautic Form's ID number, found in the list of Forms or when viewing or editing a Form, the ID is at the end of the URL. This option uses JavaScript, which means that your embedded Form is always up to date with any changes made on your Mautic Form.

- **Mautic Landing Page**: ``{form= ID#}``
- **Drupal 7.x**: ``{mauticform id =ID# width=300 px height=300 px}`` - be sure to change the width and height to the appropriate size for your website.

.. warning::
  This shortcode doesn't work for Drupal 8.x - it's recommended to use the Embedded option instead.

- **Joomla!**: ``{mauticform ID#}``
- **WordPress**: ``[mautic type="form" id=ID#]``

Embedded
==============

.. image:: images/forms/embed_form.png
  :width: 600
  :alt: Screenshot showing the options for embedding a Mautic Form.

The Embedded option for embedding Mautic Forms uses JavaScript and ensures that the Forms on your website are always up to date with what you have set in Mautic. If you make changes to the Form in Mautic, you don't have to worry about re-copying the Form code everywhere you use the Form. Features including auto-fill and progressive profiling **only** works with the Embedded option.

.. vale off

.. note::

   The Embedded snippets - both the JavaScript ``<script>`` snippet and the IFrame snippet - use your configured **Site URL**. This includes its scheme, host, and base path, not just the domain you're currently viewing Mautic on. To control where the embedded code points, set the :ref:`Site URL <site-url>` under **Configuration** > **System Settings** > **General Settings**. If you haven't set the **Site URL**, the snippets fall back to the current request host.

.. vale on

Via JavaScript
~~~~~~~~~~~~~~

Other than using shortcodes with a CMS Plugin, this is the recommended method for embedding your Mautic Forms. Copy the line of code in the box and paste it into your website where you want the Form to display.

.. vale off

Via IFrame
~~~~~~~~~~

.. vale on

IFrames can be more difficult to use, and blocking by browsers is more likely, however there are sometimes where using an IFrame is preferable. Be sure to adjust the width and height for the space required to fit the Form. The visitor may need to scroll within the IFrame depending on the resolution of their browser. It's possible to display an error message in the event that the visitor's browser doesn't support IFrames, by editing the text between the ``<p>`` and ``</p>`` tags before copying the code and pasting it into your website.

Self-hosted
===========

.. image:: images/forms/embed_form_manual.png
  :width: 600
  :alt: Screenshot showing the options for manually embedding a Mautic Form.

The Self-hosted option does provide more flexibility to extend Forms with JavaScript snippets and custom styling, however it's a manual process and any changes made within Mautic after copying the code won't be automatically reflected on your website unless you re-copy and paste the new HTML code.

.. note::
  Before copying the code to embed your Mautic Forms, ensure that you are on the correct domain name - not a staging area or internal reference for example - as the Form embed code references the URL.

#. Copy the JavaScript code in the first box, and paste it into the head or body of your page. If you have multiple Mautic Forms on the same page, add this once only.
#. Copy the HTML code in the second box, and paste it where you wish to display the Form.
#. If you have Render Style set to Yes in the Form, the code includes the styling. If you have Render Style set to No, there is no styling included with the code, and the Form styling comes from the CSS from your website.

.. vale off

Creating conditional Form fields
********************************

.. vale on

Mautic allows you to create conditional fields within Forms. This allows you to manage a set of dependencies between fields, so that the fields display only with certain conditions.

To create conditional fields, you must first create any :doc:`/contacts/custom_fields` and use these fields within a Form.

.. vale off

Creating Custom Fields
======================

.. vale on

Using an example of wanting to show specific types of car based on the manufacturer, you would create the following Custom Fields:

- **Car manufacturer**: this field should be of the Select data type. In this example, the options for this field are Ford, Nissan, Peugeot, and Fiat.
- **Ford cars**: this field should be of the Select - Multiple data type. In this example, the available options for this field are Focus, Mustang, Fiesta, and Galaxy.

Adding conditional fields to a Mautic Form
==========================================

Once you have created the required Custom Fields, add the parent field to the Form as detailed previously, and add the relevant information in the tabs.

.. note::
  When using conditional fields, only ``Select``, ``Select - Multiple`` and ``Boolean`` field types are valid as the parent field.

.. image:: images/forms/conditional_fields_1.png
  :width: 600
  :alt: Screenshot showing the parent field for a conditional field on a Mautic Form

If you have defined the values in the Custom Field, turn the first switch to Yes to use those values. Otherwise, create the labels and values in the Properties tab. You can also associate the Form Field with a Contact field where appropriate.

.. image:: images/forms/conditional_fields_2.png
  :width: 600
  :alt: Screenshot showing the configuration of a parent field

Once saved, an option displays to add a conditional field.

.. image:: images/forms/conditional_fields_3.png
  :width: 600
  :alt: Screenshot showing option to add a field based on the value of an existing field

In this example, select the ``Checkbox Group`` option, and under the Condition tab, choose ``including`` and ``Ford``.

.. image:: images/forms/conditional_fields_4.png
  :width: 600
  :alt: Screenshot showing selection of parent field

This means that when the visitor selects Ford, the Form displays this field.

There are two options:

- **including**: if you want the child field to appear only if the selected value on the Form for the parent field **does match** the value/s specified
- **excluding**: if you want the child field to appear only if the selected value on the Form for the parent field **doesn't match** the value/s specified

It's possible to set Any value to Yes, then the child field shows for any value of the parent field. This removes the filters to select an option.

Map the field to a Contact field as appropriate, and under the Properties tab, either select to use the options in the Custom Field, or specify labels and options.

Once saved, the Form displays the conditional field nested underneath the parent field.

.. image:: images/forms/conditional_fields_5.png
  :width: 600
  :alt: Screenshot showing child field nested underneath the parent field

Blocking Form submissions from specified domains
************************************************

Sometimes it's necessary to block certain domains from submitting Forms - for example to restrict access to proprietary content and reduce the volume of unqualified Contacts.

Configuring blocked domains
===========================

To configure globally blocked domains - applying to all Forms in your Mautic instance - go to the Forms section in :doc:`/configuration/settings`.

.. image:: images/forms/block_domains_global.png
  :width: 600
  :alt: Screenshot showing global domain blocking

Specify domains, one per line, using either full Email addresses or entire domains using an asterisk before the domain name, which acts as a wildcard. Ensure you save your changes.


Applying domain name filtering to a Form
========================================

To apply domain name filtering on a Mautic Form, add an Email field to the Form - after setting up the domain exclusions in the previous step - and under the Validation tab, set the Domain name submission filter switch to Yes.

.. image:: images/forms/block_domains_form.png
  :width: 600
  :alt: Screenshot showing domain blocking used in a Mautic Form

It's advised to provide a helpful message to display if the visitor tries to use an Email address from a blocked domain, to help them understand what the problem is.

.. vale off

Form data maintenance commands
******************************

.. vale on

Mautic provides CLI commands to clean up orphan Form data. These commands are useful for database maintenance when you delete Forms, Form submissions, or Contacts but related data remains.

Deleting orphan Form results tables
===================================

When you delete a Form in Mautic, the associated ``form_results_<form_id>_<form_alias>`` table may remain in the database. To remove these orphan tables:

.. code-block:: shell

   bin/console mautic:forms:delete-results-table

This command identifies Form results tables that no longer have an associated Form and removes them from the database. This helps reduce database size and keeps your database clean.

Deleting orphan Form submission records
=======================================

When you delete Form submissions, Mautic may not always remove the corresponding records in the Form results table. To clean up these orphan records:

.. code-block:: shell

   bin/console mautic:forms:delete-orphan-form-submission-records-from-form-results-table

This command scans all Form results tables and removes records where the associated Form submission no longer exists. It processes records in batches of 5,000 to prevent performance issues on large databases.

.. vale off

Deleting Form submissions of deleted Contacts
=============================================

.. vale on

When you delete a Contact, Mautic keeps the Contact's Form submissions and the values they submitted in the Form results tables, such as their name and Email address. These records no longer belong to a Contact, but they still contain personal data and still appear in the Form results. To delete them, for example to meet data protection requirements such as GDPR, run this command.

.. code-block:: shell

   bin/console mautic:forms:delete-submissions-of-deleted-contacts

This command deletes the submissions of deleted Contacts, their records in the Form results tables, and the files that the Contacts uploaded through **File** fields, for all Forms. It deletes them in batches. After each batch, it updates the Form's submission count, so a Form that reached its :ref:`submission limit <Submission limits>` accepts submissions again when the count drops below the limit. If a batch fails, the command stops and keeps the submissions of that batch, and the next run tries them again.

When you delete a Contact, Mautic also records the deleted Contact in the Contact's Form submissions. This applies when you delete Contacts one at a time or in a batch, in the Mautic UI or through the API. The command only deletes submissions with this record, so it keeps these submissions:

* Submissions that never had a Contact. A submission has no Contact when the Form doesn't map any field to a Contact or Company field and Mautic doesn't track the person who submitted it. Mautic doesn't track the submitter in these cases:

  * The Form uses Kiosk Mode, or you set **Track submitters on form submission** to **No** in the :ref:`Form settings`.
  * The browser sends a privacy signal.
  * The request comes from a bot.

  For more information, see :ref:`Automatic tracking filtering`.

* Submissions of Contacts that you deleted before you updated to a Mautic version that includes this command.
* Submissions of Contacts that the ``mautic:maintenance:cleanup`` command deletes, because it doesn't record them. This includes anonymous Contacts and the identified Contacts it deletes with the ``--gdpr`` option. For more information, see :ref:`Clean up old data cron job`.

When you merge two Contacts, Mautic moves the Form submissions to the Contact that remains, so the command doesn't delete them.

The command deletes the uploaded files of a submission before it deletes the submission. If it can't delete a file, it keeps the submission so that the next run can try again, and shows how many submissions it kept for each Form. Look in the Mautic log for the files that it couldn't delete.

The command accepts these options:

* ``--form-id=<ID>`` or ``-i <ID>`` deletes the submissions of one Form only.
* ``--exclude=<ID>`` or ``-d <ID>`` keeps the submissions of a Form. To exclude several Forms, repeat the option, for example ``--exclude=3 --exclude=7``. You can't combine ``--exclude`` with ``--form-id``.
* ``--batch-limit=<number>`` or ``-l <number>`` sets how many submissions to delete in each batch. The default is 1,000.
* ``--dry-run`` counts the submissions of deleted Contacts for each Form without deleting anything. Run this first to see what the command deletes.

After the command runs, some IP addresses might no longer belong to any record. To delete them, run ``bin/console mautic:unusedip:delete``.

To keep the Form data of deleted Contacts out of your database, run this command as a Cron job, for example once a day. For how to set up Cron jobs, see :doc:`/configuration/cron_jobs`.

.. note::

   Mautic intends these commands for one-time cleanup or periodic maintenance. Starting from the version that introduced these commands, Mautic automatically deletes Form results table records when you delete submissions through the UI.
