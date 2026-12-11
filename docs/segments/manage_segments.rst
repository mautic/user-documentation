Managing Segments
#################

Segments in Mautic are lists or groups of Contacts. Use Segments to send Emails, trigger Campaigns, or for analysis. You can add and remove Contacts from **static** and **dynamic** Segment types.

Segments provide ways to easily organize your Contacts. There are a variety of fields available for configuring these Segments.

.. vale off

Creating a Segment
******************

.. vale on

#. To create a new Segment, navigate to Segments in the menu, and click the **New** button.

#. In the **Details** tab, add a **Name**, **Public name**, and **Description** to your Segment.

   |

   .. image:: images/create-segment.png
      :width: 700
      :alt: Screenshot showing creating a Segment.

   |

#. Fill in other options:

   * **Visible to other Users** - This option determines if the Segment is available for all Users to see and use, or only the User who created the Segment.
   * **Available in Preference Center** - If set to **Yes**, Contacts can see and opt into or out of the Segment on a **Preference Center** interface. The Segments display if the Preference Center has the **Segment List** slot type.
   * **Active** - If set to **No**, the Segment won't be available for use in filters for other Segments, as a Contact source in Campaigns, modify Segment actions, etc. You still see the Segment in your Segments list, but it won't exist anywhere else in Mautic.

   * **Public name** - Users can set a different name for the Segment, which is visible to Contacts in the Preference Center options.

     On the **Details** tab, static and dynamic Segments also have the option to display a different public name for a Segment.

.. vale off

Finding Preference Center Segments
**********************************

.. vale on

To review which Segments Contacts can manage from the Preference Center, filter the Segments list.

#. Go to **Segments**.

#. Next to the search box, click the **Quick filters** button - the funnel icon. The **Others** group contains **Preference Center**.

   |

   .. image:: images/segments-quick-filters-button.png
      :align: center
      :alt: Segments list with Segments highlighted in the main menu and the Quick filters funnel icon highlighted next to the search box

   |

#. Select **Preference Center**, then click **Apply selected**.

   |

   .. image:: images/segments-quick-filters-apply-selected.png
      :align: center
      :alt: Open Quick filters panel with Preference Center selected under Others and the Apply selected button highlighted

   |

The list shows only the Segments with **Available in Preference Center** set to **Yes**, and Mautic adds the ``is:preference`` command to the search box. To find the Segments that aren't available in the Preference Center, search for ``!is:preference`` instead.

|

.. image:: images/segments-preference-center-filter-results.png
   :align: center
   :alt: Segments list filtered to Preference Center Segments, with the is:preference command highlighted in the search box

|

The filter also lists inactive Segments, but the Preference Center only displays Segments that are active.

.. vale off

Viewing Contact Segments
************************

.. vale on

.. vale off

When viewing all Segments, the **# contacts** column shows the number of Contacts included in each specific Segment. The **Building** or **Building (X Contacts)** label appears during the creation of a new Segment or when modifying an existing Segment's filter and remains visible until the building process completes.

.. vale on

.. image:: images/contact_segments.png
   :width: 700
   :alt: Highlight Segments' Contacts column that consists of Contacts count and building labels

.. vale off

Viewing a Segment's statistics
******************************

.. vale on

When you open a Segment, the detail view shows a row of stat cards that summarize its membership. Each card shows a count and links to the Contacts interface filtered to those Contacts. The cards appear only if you have permission to view Contacts.

.. image:: images/segment_contacts_stat_cards.png
   :width: 700
   :alt: Segment detail view showing five stat cards - Total, Active, Manually added, Filter added, and Manually removed - each with a count of Contacts.

.. vale off

* **Total contacts** - All Contacts in the Segment.
* **Active contacts** - Contacts in the Segment who don't have a 'Do Not Contact' status for Email.
* **Manually added contacts** - Contacts who joined the Segment outside its filters. This includes Contacts that a User adds through the UI, the API, or a batch update. It also includes Contacts that a Campaign action, a Form submit action, a Point Trigger, or a CSV import with a default Segment adds, and Contacts who subscribe through the Preference Center. Mautic keeps these Contacts in the Segment even when they don't match its filters.
* **Filter added contacts** - Contacts that Mautic added to the Segment because they match its filters. This card appears only for Segments that have filters configured.
* **Manually removed contacts** - Contacts removed from the Segment outside its filters, for example by a User, through the API, or by a Campaign action, a Form submit action, or a Point Trigger. Mautic keeps these Contacts out of the Segment even when they match its filters, so they don't count toward the other cards.

.. vale on

.. vale off

Exporting Contacts of a Segment
*******************************

.. vale on

To export Contacts of a Segment:

#. Click the **View X Contacts** label for the Segment that you want to export. This opens the Contacts interface.

   |

   .. image:: images/segments_view_contacts_label.png
      :width: 700
      :alt: Highlight of view 1 Contact label at Mautic Contact Segments interface.

   |
#. Click the up and down icon next to the search bar to open the **Import/Export** options.
#. Click **Export to CSV** or **Export to Excel** to export the Contacts in your preferred format.

   |

   .. image:: images/import_export_contacts_segment.png
      :width: 700
      :alt: Screenshot showing Contacts matching that particular Segment.

.. vale off

Static Segments
***************

.. vale on

Static Segments aren't filter-based. Adding Contacts to a Segment in done in one of the following ways:

.. vale off

Manually moving Contacts
========================

.. vale on

The two manual options to move a Contact into a static Segment are:

.. vale off

Batch updating Contacts
-----------------------
  .. vale on

1. Use search filters in the Contacts section of Mautic to find the Contacts to change.

2. Select the checkboxes next to those Contacts.

3. Click the green arrow which appears at the top of the column.

4. Select **Change Segments** from the list.

.. image:: images/batch-update-segment.png
  :width: 500
  :height: 500
  :alt: Screenshot showing batch change Segment.

5. Choose the **Segments** to add or remove Contacts from.

6. Click **Save**.

.. image:: images/change-segment-batch-contact.png
  :width: 700
  :alt: Screenshot showing Change Segment.

.. vale off

Adding individual Contacts
--------------------------

.. vale on

1. Navigate to the Contact record you want to change.

2. Click the arrow in the top right, next to **Edit/Send Email/Close**.

3. Select **Preference**.

.. image:: images/individual-contact-preference.png
 :width: 500
 :height: 300
 :alt: Screenshot showing individual change Segment.

4. Click **Segments**.

5. Choose the Segments you'd like to add the Contacts to or remove Contacts from.

6. Click **Save**.

.. image:: images/individual-change-segment.png
 :width: 700
 :alt: Screenshot showing individual change Segment.

.. vale off

Using a Campaign action
=======================

.. vale on

Inside a :ref:`Campaign<campaigns overview>`, you can add or remove Contacts from Segments using the **Modify Contact's Segment** action. To add Contacts to a Segment, you must have already created the Segment and set it to **Public Segment = Yes**.

1. In the Campaign builder, click the bottom connector.

  .. image:: images/campaign-builder-connector.png
    :alt: Screenshot Campaign builder connector.

2. Select **Action**.

3. In the list of actions, select **Modify Contact's Segments**.

4. Choose from the list of existing Segments you want to add or remove your Contact from.

  .. image:: images/modify-segments.png
    :alt: Screenshot showing list of existing Segments.

5. Click Save and close.

.. vale off

Form submit action
==================

.. vale on

.. vale off

**Modify Contact's Segment** is available as a submit action on :ref:`Forms<creating a new form>`.

.. vale on

1. Click **Actions**.

2. From the **Add new submit action** menu, select **Modify Contact's Segments.**

.. image:: images/form-submit-action.png
    :alt: Screenshot showing Form submit action.

3. Add a Title for the submit action and add a **Description** - optional.

4. Select the Segments you'd like to add the Contact to or remove the Contact from.

5. Click **Add**.

.. vale off

Points trigger
==============

.. vale on

Once a Contact has accrued an assigned number of Points, the system can add them to a Segment. This may be a Segment for your most engaged Contacts who become eligible for special offers, or a Segment your sales team reviews to find strong prospects.

.. image:: images/points-trigger.png
    :alt: Screenshot showing Points trigger.

1. In the **Points** section of the platform, select **Manage Triggers**.

2. Click **+New**.

3. Give your trigger a **Name** and **Description**.

4. Enter the **Minimum number of Points** for adding a Contact to your Segment.

5. Decide if you'd like to add all Contacts with at least that number of Points to the Segment:

.. tip::

    * If you only want to add new Contacts who reach the threshold to this Segment, select **No** - default.

    * To add all existing Contacts with at least a certain number of Points to the Segment, toggle the switch to **Yes**.

1. Click **Events**.

2. Click the menu for **Add an event** and select **Modify Contact's Segments**.

3.  Add a **Title** for the event and a **Description** - optional.

4.  Select the Segments you'd like to add to or remove the Contact from.

5.  Click **Add**.

6.  Click **Save & Close**.

This accomplishes the same thing as creating a Dynamic Segment with a filter for Points, the operator ``greater than (or equal to)``, and the minimum number of Points. The difference is if you only want to add Contacts to a Segment who reach the point value after creating this trigger to a Segment, you can.

.. vale off

CSV upload
===========

.. vale on

If you have a list outside of Mautic, saved as a UTF-8 encoded CSV file, you can upload the list directly into a Mautic Segment.

1. Click **Contact**.

2. Click the menu in the upper-right hand corner and select **Import**.

3. Ensure the file is in a UTF-8 CSV format. Select your file then click **Upload**.

4. At the top of the next screen, select the Segment you want to add the Contacts to.

5. Map the appropriate fields from the file. Remember to always map the unique identifier, so you don't create duplicates.

6. Click **Import**.

If your file is larger than 1,000 rows, the system changes screens and informs you once the file has uploaded. After the upload is complete, click the Segments section of the platform to see the added Contacts.

.. vale off

Dynamic Segments
****************

.. vale on

.. image:: images/filtering.png
    :alt: Screenshot showing Segment filters.

Mautic moves Contacts into and out of dynamic Segments based on the filters applied to the Segment. As the data associated with the Contact updates, including Company associations and behaviors, Mautic updates Segment membership.

Configuring Segment filters
===========================

.. image:: images/filter-list.png
    :width: 400
    :alt: Screenshot showing Segment Filters List.

1. Create a new Segment by clicking the **+New** button.

2. In the **Details** tab, add a **Name**, **Public name** and **Description** to your Segment.

3. Click the **Filters** tab to add filters.

4. Click the **Choose one**… menu and search for the field you'd like to Segment by.

.. attention::

  Listed below are four types of fields:

  * Contact fields

    * Set Fields to **Available for Segments = Yes** in your Custom Field manager to display here.

  * Contact behavior and actions

    .. vale off

    * Behavioral date filters, such as **Read any email (date)** and **Sent any email (date)**, evaluate the most recent date when a Contact has multiple occurrences. For example, if a Contact read emails on January 1 and March 15, the **Read any email (date)** filter evaluates March 15 as the Contact's read date.

    .. vale on

  .. vale off

  * **Contact's primary company** fields

    * Set Fields to **Available for Segments = Yes** in your Custom Field manager to appear here.

    * Mautic evaluates only the Contact's primary Company. Secondary Companies don't affect the result.

    * Negative operators, such as **is not equal to**, **doesn't contain**, and **is empty**, also match Contacts that have no primary Company.

  * **Any associated company** fields

    * These are the same Company fields, evaluated against every Company associated with the Contact.

    * Mautic adds a Contact when at least one of its Companies, primary or secondary, matches the filter. For example, **Country** **is equal to** 'Belgium' matches a Contact whose primary Company is in France if one of its secondary Companies is in Belgium.

    * Negative operators also need only one matching Company. **Country** **is not equal to** 'Belgium' matches a Contact with a Company in France, even if another of its Companies is in Belgium.

    * Contacts without any associated Company never match these filters, including negative operators.

  .. vale on

5. Add more filters, using the **And** and **Or** operators. An **Or** operator creates a new group of filters which can include And operators.

6. Click **Save and close**.

.. note::

    Segments are rebuilt according to how frequently you fire your :ref:`cron jobs<segment cron jobs>`.

    * If a Segment fails to rebuild for a predetermined length of time, Mautic displays a notification alerting you of an error. For information on defining this time period, see :ref:`Segment settings<segment settings>`
    * Mautic supports include/exclude operators with pipe-separated ``|`` values in the Text field types in Segment filters. You can paste the values from a spreadsheet.

.. vale off

Using Date Filters
==================

.. vale on

You can create dynamic Segments by using date filters.

.. note::

  The date format for values stored in the database is ``YYYY-MM-DD``. For example, December 11, 2020 is stored as 2020-12-11 and November 12, 2020 is stored as 2020-11-12. To update the display format for dates, go to **Settings > Configuration > System Settings > System Defaults**. However, this doesn't alter the storage format in the database.

.. vale off

Operators
=========

.. image:: images/operators.png
    :alt: Segment Filters tab showing Date added and Date last active filters with the and/or condition dropdown open.
    :width: 943

.. vale on

You must ensure that you use the correct operator and time frame to build an effective Segment.

Once you've selected a date field as your filter, such as the default **Date last active** field or a custom **Birthday** field, you'll have a list of operators to choose from:

.. vale off

* **Is equal to** - The value on the Contact record exactly matches the filter value.
* **Is not equal to** - The value on the Contact record is any value that doesn't match the filter value.
* **Greater than** - The value on the Contact record is at a later date in time than X date.

  For example, ``Greater than`` today means anytime from tomorrow until the end of time.

* **Greater than or equal** - The value on the Contact record is either at a later date in time than or including X date.

  For example, ``Greater than or equal`` today means anytime from today until the end of time.

* **Less than** - The value on the Contact record is at an earlier date in time than X date.

  For example, ``Less than today`` means anytime from the beginning of time until yesterday.

* **Less than or equal** - The value on the Contact record is at an earlier date in time than X date.

  For example, ``Less than or equal today`` means anytime from the beginning of time until today.

* **Is empty** - No value exists in the field on the Contact record.
* **Is not empty** - A value exists in the field on the Contact record.
* **Contains** - This operator isn't supported in date or date-time fields, don't use it.
* **Doesn't contain** - This operator isn't supported in date or date-time fields, don't use it.
* **Matches pattern** - Segment includes Contacts with values that match the specified regular expression pattern. If you aren't proficient with regular expression, don't use this operator.
* **Does not match pattern** - Segment includes Contacts with values that don't match the specified regular expression pattern. If you aren't proficient with regular expressions, don't use this operator.
* **Starts with** - Segment includes Contacts whose field values begin with the specified numbers. These filter values should generally reference years, or years and months.

  For example, a value of 19 matches any Contacts whose field value has a year in the 1900^s. A value of 200 matches Contacts with a year value between 2000 and 2009 and a value of 2020-11 matches Contacts with a field value in November 2020.

* **Ends with** - Segment includes Contacts whose field values end with the specified numbers. These filter values should generally reference days, or months and days.

  For example, a value of 1 matches anyone whose field value is on the 1^st, 21^st, or 31^st of any month but a value of 01 matches the 1 st of a month. A value of 01-01 finds Contacts whose value is for January 1 of any year.

* **In list** - Segment includes Contacts with the specified filter value anywhere in the field value.
* **Between** - The value on the Contact record falls within a date range you set, including both the start and end dates. See :ref:`Between and not between <between and not between operators>`.
* **Not between** - The value on the Contact record falls outside a date range you set. See :ref:`Between and not between <between and not between operators>`.

.. vale on

.. image:: images/operators-2.png
    :alt: Segment filter operator dropdown expanded for a date field, showing the Mautic operator labels such as is equal to, more recent than, contains, and in list.
    :width: 752

Once you have selected the field, you can then choose the type of operation to perform. These vary depending on the way you wish to filter your Contacts.

.. vale off

In the last and In the next
===========================

.. vale on

The **In the last** and **In the next** operators let you build rolling date filters that never need manual updates. Instead of an absolute date, you enter a whole number for the interval and choose a unit of **days**, **months**, or **years**.

* **In the last** - Matches Contacts whose date value falls on or after the date X days, months, or years before the day Mautic builds or rebuilds the Segment, and on or before that build or rebuild day. X is the number you enter in the filter value. Mautic treats both boundary days as whole calendar days.

  For example, with a value of 10 days, if Mautic builds or rebuilds the Segment on June 12, 2024, it includes Contacts whose field value is between June 2, 2024 00:00:00 and June 12, 2024 23:59:59.

* **In the next** - Matches Contacts whose date value falls on or after the day Mautic builds or rebuilds the Segment, and on or before the date X days, months, or years after that build or rebuild day. X is the number you enter in the filter value. Mautic treats both boundary days as whole calendar days.

  For example, with a value of 10 days, if Mautic builds or rebuilds the Segment on June 12, 2024, it includes Contacts whose field value is between June 12, 2024 00:00:00 and June 22, 2024 23:59:59.

These operators work with date and date-time fields. This includes the standard **Date added**, **Date identified**, **Date modified**, and **Date last active** fields, any Custom Field of type date or date-time on a Contact or Company, and behavioral date fields such as **Read any email (date)**.

The interval must be a whole number greater than zero. If you leave it blank or enter zero, a negative number, or a value that isn't a whole number, Mautic shows a validation error and won't save the Segment.

.. _between and not between operators:

.. vale off

Between and not between
=======================

.. vale on

Use the **between** and **not between** operators to filter on a fixed date range, for example, to find Contacts last active from January 1, 2024 to March 31, 2024. Unlike **In the last** and **In the next**, the range stays the same each time Mautic rebuilds the Segment.

These operators work with date and date-time fields. When you select one of them, the filter shows a **From** box and a **To** box in place of the single value box.

#. Select the **From** box and pick the first day of the range in the date picker.
#. Select the **To** box and pick the last day of the range.

The date picker doesn't let you pick a **From** date later than the **To** date, or a **To** date earlier than the **From** date.

* **Between** - Matches Contacts whose date value falls from 00:00:00 on the **From** date through 23:59:59 on the **To** date. Both boundary days count as whole calendar days.
* **Not between** - Matches Contacts whose date value falls before the **From** date or after the **To** date. For fields on the Contact record, it also matches Contacts with no value in the field.

You must enter both dates in the format the date picker uses, such as 'Jan 1, 2024'. If you leave a date blank or type it in another format, Mautic doesn't save the Segment and shows this error:

.. vale off

'The date must be in the format 'M j, Y' (e.g. 'Jan 1, 2021'). Use the date picker to select a date.'

.. vale on

Operators for select fields
===========================

Select-type fields come in two kinds, each with its own set of operators. Other field types, such as text, number, and date fields, use the operators described earlier.

Single-select fields hold one value at a time. These include the standard Country, Timezone, Region, and Locale fields, along with any Custom Field created with the **Select** field type. They offer these operators:

.. vale off

* **Is equal to** - The Contact's value exactly matches the selected option.
* **Is not equal to** - The Contact's value doesn't match the selected option.
* **Is empty** - The Contact has no value for this field.
* **Is not empty** - The Contact has a value for this field.
* **Matches pattern** - The Contact's value matches the specified regular expression pattern.
* **Does not match pattern** - The Contact's value doesn't match the specified regular expression pattern.
* **Includes any of** - The Contact's value matches at least one of the selected options.
* **Excludes any of** - The Contact's value matches none of the selected options.

.. vale on

A multiselect field is a Custom Field created with the multiselect field type, which lets a Contact hold more than one value at once. A field is only multiselect if you create it with this field type, not simply any field that isn't one of the single-select fields described earlier. Because these fields can hold several values, they offer a different set of operators:

.. vale off

* **Includes any of** - The Contact's values include at least one of the selected options.
* **Excludes any of** - The Contact's values include none of the selected options.
* **Includes all of** - The Contact's values include every selected option.
* **Excludes all of** - The Contact's values don't include every selected option.
* **Is empty** - The Contact has no value for this field.
* **Is not empty** - The Contact has a value for this field.

The two sets aren't identical. A multiselect field doesn't offer **Is equal to**, **Is not equal to**, **Matches pattern**, or **Does not match pattern**, since those compare against a single value. Instead, it adds **Includes all of** and **Excludes all of** to match against every selected value.

.. vale on

.. note::

   The ``Includes all of`` and ``Excludes all of`` operators appear only for multiselect fields, since they require a Contact to hold more than one value. Single-select fields, such as Country, Timezone, Region, and Locale, hold only a single value, so these operators don't apply.

.. vale off

Matching part of a string
=========================

.. vale on

There are 5 filters you can use for matching part of a string:

* ``starts with``
* ``ends with``
* ``in list``
* ``contains``
* ``matches pattern``

The first three filters match strings as you enter them. The ``contains`` filter is for advanced Users - you can specify which type you want to use with the ``%`` character:

* ``My string%`` is the same as ``starts with`` filter with ``My string`` value.

* ``%My string`` is the same as ``ends with`` filter with ``My string`` value.

* ``%My string%`` is the same as ``in list`` filter with ``My string`` value.

* ``My string`` is the same as ``in list`` filter with ``My string`` value.

A few notes for text filters:

* You should use ``starts with``, ``ends with``, ``in list`` rather than ``contains`` as they're more specific, and therefore can be more effective.

*  A ``%`` character in the middle of the string has no special meaning. An ``in list`` filter with ``my % string`` searches for a string with ``%`` in the middle. The same is TRUE for a ``contains`` filter with ``%my % string%`` value. There is no need to escape this character.

* Mautic searches for the ``%`` character in a value for the ``contains`` filter, if finding at least one ``%`` Mautic doesn't perform any modification.

You can use regular expressions in a ``matches pattern`` filter. Mautic recognises all common operators like ``|`` for OR  - for example ``first string|second string``, character sets including ``[0-9]``, ``[a-z0-9]`` and so forth, repetitions (``+``, ``*``, ``?``) and more.

You have to escape special characters with ``\`` if you want to use them as matching character.

Learn more about :xref:`Regex`.

.. note::

  MySQL (and Mautic) uses ``POSIX`` regular expressions, which could behave differently from other types of regular expressions.

.. vale off

Date options
============

.. vale on

Date filters allow you to choose a date via DatePicker:

.. image:: images/date-filters.png
    :alt: Screenshot showing DatePicker.

However, you can specify much more here. Mautic recognizes relative formats too - these string aren't translatable:

* ``+1 hour`` / ``-2 hours`` / ``3 hours ago``
* ``+1 day`` - you can also use ``1 day``
* ``-2 days`` - you can also use ``2 days ago``
* ``+1 week`` / ``-2 weeks`` / ``3 weeks ago``
* ``+5 months`` / ``-6 months`` / ``7 months ago``
* ``+1 year`` / ``-2 years`` / ``3 years ago``

.. note::

   Hour-based relative filters work with date and time fields such as **Date last active** or **Date modified**. These filters compare the full timestamp including time, not just the date portion.

**Example: consider that today is ``2022-03-05``:**

* ``Date identified is equal to -1 week`` returns all Contacts identified on 2022-02-26.
* ``Date identified less than -1 week`` returns all Contacts identified before 2022-02-26.
* ``Date identified is equal to -1 months`` returns all Contacts identified on 2022-02-05.
* ``Date identified greater or equal -1`` year returns all Contacts identified 2021-03-05 and after.
* ``Date identified greater than -1`` year returns all Contacts identified after 2021-03-05.

Beside this you can specify your date with text. These formulas are **translatable** - Mautic displays them in your current language setting.

* ``birthday`` / ``anniversary``
* ``birthday -7 days`` / ``anniversary -7 days``
* ``today`` / ``tomorrow`` / ``yesterday``
* ``this week`` / ``last week`` / ``next week``
* ``this month`` / ``last month`` / ``next month``
* ``this year`` / ``last year`` / ``next year``
* ``first day of previous month`` / ``first day of January 2022``
* ``last day of previous month`` / ``last day of January 2022``

.. tip::

   Relative date values like ``today``, ``tomorrow``, and ``this week`` work correctly regardless of your Mautic language setting. Switching languages doesn't affect how Segments evaluate these filters.

**Example: consider that today is ``2022-03-05``:**

* ``Date identified is equal to last week`` returns all Contacts identified in the specified date range, for example 2022-03-01 - 2022-03-07.
* ``Date identified less than last week`` returns all Contacts identified before 2022-02-22.
* ``Date identified is equal to last month`` returns all Contacts identified in the specified date range, for example 2022-02-01 - 2022-02-28.
* ``Date identified greater or equal last year`` returns all Contacts identified 2021-01-01 and after.
* ``Date identified greater than last year`` returns all Contacts identified after 2021-12-31.
* ``Date identified greater than first day of previous month`` returns all Contacts identified after 2022-02-01.
* ``Date identified greater than last day of previous month`` returns all Contacts identified after 2022-02-28.
* ``Custom Contact date field is equal to birthday -1 day`` returns all Contacts identified every year on 03-04 (4th march).
* ``Custom Contact date field is equal to anniversary -1 month`` returns all Contacts identified every year on 02-04 (4th february)

Once you have created your Segment, any applicable Contact is automatically added through the execution of a :ref:`cron job<import contacts cron job>`. This is the essence of Segments.

To keep the Segments current, create a cron job that executes the :ref:`command<segment cron jobs>` at the desired interval.

Through the execution of that command, Mautic adds Contacts that match the filters and removes Contacts that no longer match. Any Contacts that were manually added remain part of the list regardless of filters.

.. vale off

Delete all Contacts in a Segment
********************************

.. vale on

It's possible to delete all Contacts in a Segment manually rather than with a Campaign action. To do this, first create a Segment with filters that picks up all the Contacts you want to delete.

This is a performance precaution since deleting more Contacts at one time could cause issues. You can, however, delete multiple batches of 100 Contacts to delete larger lists.

1. Select the checkboxes next to those Contacts.

2. Click the green arrow which appears at the top of the column.

3. Select **Delete Selected** from the list.


4. Click **Delete**.

.. image:: images/select-delete.png
    :width: 200
    :alt: Screenshot showing Deleting all Contacts in a Segment.

Deleting thousands of Contacts this way in one Segment becomes a tedious task. Luckily, there is a trick how to let the background workers do the job for you.

1. Create a Campaign which has the Segment as the source

2. Use the :ref:`Delete contact action<using the campaign builder>`.

This way the ``mautic:campaign:update`` and ``mautic:campaign:trigger`` commands delete all the Contacts in the Segment, and all the Contacts added to the Segment in the future.
It's all done automatically in the background.
It's necessary to configure the :ref:`cron jobs<segment cron jobs>`.

.. danger::

  You can't recover deleted Contacts unless you restore your entire Mautic database backup. **Use with extreme caution**.

.. image:: images/mautic-delete-contacts-in-segment-88b77f09.png
    :alt: Screenshot showing deleting used Segment.

.. vale off

Deleting or deactivating a Segment
**********************************

.. vale on

.. note::

   Deleting a Segment doesn't delete its Contacts. It only removes them from the Segment, and the Contacts remain in Mautic.

Since :xref:`Mautic 4` there is a step when deleting or deactivating a Segment to ensure that it's not required as a filter by an existing Segment.

.. image:: images/deleting-used-segment.png
    :width: 300
    :alt: Screenshot deleting or deactivating a Segment

If you attempt to delete or deactivate a Segment which is in use by a filter in another Segment, an alert prompts you to edit the other Segment, removing the dependency before you delete the Segment.
