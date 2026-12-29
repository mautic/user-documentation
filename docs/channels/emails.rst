Emails
######

Mautic enables marketers to automatically send Emails directly to a group of Contacts in a Segment by using a Campaign, or send Emails on a one-time basis. Emails provide a means for direct interaction with potential customers, clients, and Contacts.

Email types
***********

.. image:: images/emails/types.png
  :width: 400
  :alt: Screenshot showing the types of Emails that are available in Mautic

There are two types of Emails: template and Segment - broadcast - Emails.

.. vale off

Template Emails
===============

.. vale on

Template Emails are transactional by default. They're used in Campaigns, Form submit actions, Point Triggers, etc. It's possible to send template Emails to the same Contact multiple times. You can't send template Emails to a Contact outside of another Mautic Component except when sending an Email directly to a Contact - in this case Mautic clones the content.

.. note::
    For this reason, template Emails sent directly to a Contact aren't associated with the template Email itself and thus stats aren't tracked against it.

.. vale off

Segment (Broadcast) Emails
==========================

.. vale on

Segment Emails are marketing Emails by default. On creation the marketer assigns Segments to the Email. This determines which Contacts receive the communication. Note that each Contact can only receive the Email once - it's like a mailing list.

.. image:: images/emails/email-segments.jpg
  :width: 400
  :alt: Screenshot showing selecting Email Segments in Mautic

This entry field is a multi-select which allows you to choose several Segments if necessary.

.. vale off

Excluding Segments
==================

.. vale on

There is a multi-select field that allows excluding Contacts belonging given Segments.

.. image:: images/emails/email-excluding-segments.png
  :width: 400
  :alt: Screenshot showing selecting Segments to exclude.

Mautic initiates the sending of these Emails with a :doc:`/configuration/cron_jobs` - see section on Send Scheduled Broadcasts - for example, Segment Emails - for more details on this.

.. vale off

Segment Email sending status
============================

.. vale on

The Email detail view shows the sending status of each active Segment Email that has Contacts still to receive it:

* **Ready to send** - The Email has no scheduled start date. To send it, select **Send** in the Email detail view, or select **Schedule** to set a start date. For an A/B test, Mautic hides these buttons. Add at least one variant, then select **Schedule sending** in the **A/B Test** panel. For more information, see :ref:`A/B testing <ab testing for Segment Emails>`.
* **Sending** - The Email is within its scheduled sending period.

In the Email list, hover over an Email's status icon to see the 'Ready to send' status.

.. _ab testing for Segment Emails:

.. vale off

A/B testing for Segment Emails
==============================

.. vale on

A/B testing lets you split test a Segment Email against one or more variants to find the version that performs best. Mautic sends each variant to a small slice of your audience, picks a winner based on criteria you choose, then sends the winning version to everyone else.

.. note::

   You can only convert a Segment Email to an A/B test before you send it. The **Convert to A/B test** card appears only on Segment Emails with zero sends.

.. vale off

Converting an Email to an A/B test
----------------------------------

.. vale on

.. vale off

#. Open a Segment Email that you haven't sent yet.
#. In the right-hand column of the Email detail view, find the **Convert to A/B test** card and select it.

   |

   .. image:: images/emails/email_ab_test_convert_card.png
      :width: 800
      :alt: The 'Convert to A/B test' card in the right-hand column of a Segment Email.

   |

#. In the **Convert to A/B test email** dialog, set the initial test parameters:

   * **How to pick the winner** - the criteria Mautic uses to choose the winning variant, such as **Read rate** or **Clickthrough rate**.
   * **Wait before picking winner** - how long Mautic waits - in hours - after sending the test Emails before it picks the winner. This gives Contacts time to open and click. The default is 24 hours.
   * **Test audience size** - the percentage of your Contacts that receive the test Emails, split evenly between variants. The remaining Contacts receive the winning version. The default is 10%.

     |

     .. image:: images/emails/email_ab_test_convert_dialog.png
        :alt: The 'Convert to A/B test email' dialog with the winner criteria, wait time, and test audience size fields.

     |

#. Click **Save & Close**.

.. vale on

These settings only set up the test. You can change them any time before the test starts sending. After conversion, the right-hand column replaces the card with the **A/B Test** panel, where you manage variants, settings, and sending from one place.

.. vale off

Managing variants
-----------------

.. vale on

You manage the whole test from the **A/B Test** panel in the right-hand column. The original Email counts as the first variant, so you need at least one more - two in total - before you can schedule the test. Until you add one, the panel shows a reminder.

Mautic divides the test audience evenly between all Active variants, including the original Email.

.. vale off

Adding a variant
~~~~~~~~~~~~~~~~

.. vale on

To add a variant:

#. Select **Add variant +**. Mautic creates a copy that you can edit.
#. Change the subject line, content, or design you want to test.
#. Click **Save & Close**.

Each variant appears in the panel tagged as an 'A/B variant' of the original Email. In the list of Emails, a variant has a symbol. When you hover over the symbol, it shows 'Is A/B variant'.

|

.. image:: images/emails/is_ab_variant_symbol.png
   :alt: The A/B variant symbol beside an Email in the Emails list, showing the 'Is A/B variant' label on hover.

|

.. vale off

Editing and deleting a variant
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. vale on

There are two ways to edit and delete a variant:

#. From individual Email variant:

   #. To edit, click the **Edit** button at the top right.
   #. To remove, click the down arrow button to open the **Options**, then select **Delete**.

#. From the list of Emails:

   #. Select the three dots icon next to the Email variant you want to modify.
   #. Select **Edit** to edit the variant or **Delete** to remove it.

.. vale off

Adjusting A/B test settings
---------------------------

.. vale on

To change the winner criteria, wait time, or test audience size after conversion, select the settings - gear icon - at the top of the **A/B Test** panel. You can adjust these values any time before the test starts sending.

.. vale off

Scheduling the A/B test
-----------------------

.. vale on

Once you have at least two variants, the panel shows a **Schedule sending** button along with a summary of the test - for example, that 10% of your Contacts receive test variants and that Mautic picks the winner after 24 hours.

|

.. image:: images/emails/ab_test_schedule_panel.png
   :height: 600
   :alt: The A/B Test panel showing the 'Schedule sending' button and a summary of the test audience percentage and winner wait time.

|

#. Select **Schedule sending**.
#. Choose the date and time to begin sending, then confirm.

The Email moves to a **Scheduled for future send** state, and the panel shows when sending starts. To change the timing, use the **Reschedule sending** button.

.. note::

   For A/B test Emails, Mautic hides the **Send** button in the header. Schedule and send the test from the 'A/B Test' panel using **Schedule sending**.

.. vale off

Sending and determining the winner
----------------------------------

.. vale on

When sending begins, Mautic sends the test Emails to the test audience and the panel shows that the test is running, along with a countdown to when Mautic picks the winner.

After the wait time passes, Mautic evaluates each variant against your chosen winner criteria, marks the best performer with a **Winner** badge in the panel, and sends the winning version to the remaining Contacts.

You don't have to wait for the automatic pick. Once the test starts sending, you can end it on any Active variant you choose. Each Active variant's row in the **A/B Test** panel shows a **Make winner** trophy action. The variant the statistics currently favor shows a filled trophy, and the other Active variants show an outline trophy. You can promote any Active variant, whichever trophy it shows.

To promote a variant, select its **Make winner** trophy, then select **Make winner** in the confirmation dialog.

.. note::

   Before you promote a variant, review what confirming does. Mautic:

   * sets the chosen variant as the main Email
   * turns off the other variants
   * stops the A/B test

Mautic then sends the winning Email to the remaining Contacts the next time the ``mautic:broadcasts:send`` command runs.

.. vale off

Viewing A/B test results
------------------------

.. vale on

Once the test is sending, the panel shows an **A/B Test Stats** button. Select it to compare how each variant is performing and to see which variant Mautic picked as the winner.

|

.. image:: images/emails/ab_test_stats.png
   :width: 800
   :alt: The A/B Test Stats view comparing the performance of each variant and highlighting the variant Mautic selected as the winner.

|

Email formats
*************

In Mautic, it's possible to create Emails in both full HTML as well as basic text format - delivered as necessary to Contacts based on what their client supports. This is an important part of creating a strong relationship with Contacts by providing relevant information in the correct format.

.. vale off

Managing Emails
***************

.. vale on

Email overview
==============

The Email overview allows at-a-glance information regarding the success or failure of a particular Email. You can quickly see relevant information in regards to opens, bounces, successful click-throughs and other important statistics.

.. _Email content preview:

Email content preview
======================

.. vale off

The Email details page shows a rendered preview of the Email content in the right column, so you can see how an Email looks without opening the Builder or a separate tab. This is handy when you're comparing several Emails to find the one you want.

The preview reflects your selection in the **Preview URL** panel below it. Choose an A/B variant from **Show preview for A/B variant**, a translation from **Show preview for translation**, or enter a Contact in **Show preview for contact** to see the Email as that Contact would receive it. Enter a Company in **Show preview for company** to fill Company field tokens, such as ``{companyfield=companyname}``, with that Company's values. If you don't select a Company, Mautic uses the selected Contact's Companies. When you haven't selected a Contact, or the Contact has no Companies, Mautic uses sample Company data. Mautic reloads the preview automatically to match the version you've selected.

.. image:: images/emails/email_details_preview.png
   :width: 600
   :align: center
   :alt: Rendered Email content preview in the right column of the Email details page.

|

.. vale on

.. vale off

Opening and downloading the Email preview
-----------------------------------------

.. vale on

To review the Email at full size, or to hand its rendered HTML to someone else, open it in its own tab:

#. In the Email details view, select a Contact, a Company, or both in the **Preview URL** panel if you want the preview to use their data.
#. Select the open link icon beside the Preview URL. The Email Preview opens in a new tab.
#. To switch the data the preview uses, enter a different Contact in **Contact** or a different Company in **Company** at the top of the Email Preview. Mautic reloads the preview with your selection.
#. To save the rendered Email, select **Download HTML**. Mautic downloads an HTML file with all tokens replaced. The filename combines the selected Company's name, or the Contact's first name when you haven't selected a Company, with the Email name. If you haven't selected a Contact or a Company, the filename uses only the Email name. Mautic writes it in lowercase with hyphens between words - for example, ``acme-welcome-email.html``, or ``welcome-email.html`` with no selection.

You can only preview a Contact's data if you have permission to view that Contact. Otherwise, Mautic shows the preview with sample Contact data and a message that you don't have access to the Contact.

The same applies to Company data. Your Role's **Contacts** permissions control which Companies you can preview. **View Own** covers Companies you own - or created, if the Company has no owner - and **View Others** covers all other Companies. Administrators can preview any Company. Without permission, Mautic ignores the selected Company and uses the selected Contact's Companies, or sample Company data if you haven't selected a Contact. When you download the preview, Mautic leaves the Company's name out of the filename and shows a message that you don't have access to the Company.

To let people without a Mautic login open the Preview URL, activate the Email and turn on public preview with the toggle beside the Preview URL. Turn the toggle off to stop public access. People who open the Preview URL without logging in always see sample Company data, even when the URL includes a Company.

Segments used
=============

.. vale off

On a Segment Email's detail page, Mautic lists the Segments the Email targets in a **Segments used** section below the content preview. Each Segment appears as a colored tag, so you can see at a glance which audiences receive the Email. This section only appears for Segment - broadcast - Emails, not template Emails.

.. image:: images/emails/segment_used.png
   :align: center
   :alt: A Segment Email detail page showing the Segments used panel with each targeted Segment as a colored tag.

|

The tag colors are decorative and carry no meaning. Mautic assigns them in order from a fixed palette.

Each tag links to the Segment's detail page when you have permission to view that Segment. Mautic checks this permission for each Segment separately, so if you can view some of the targeted Segments but not others, only the ones you can view appear as links - the others still show their names as plain tags. A User who can view Emails but not Segments sees every Segment name without a link.

For more information on Segments, see :doc:`/segments/manage_segments`.

.. vale on

.. vale off

At the top of the Email details page, a row of stat cards summarizes how the Email is performing. Each card links to a filtered Contact list, so you can see exactly which Contacts it represents.

.. image:: images/emails/email_stat_cards.png
   :alt: Row of four stat cards - Sent, Read, Queued, and Pending - at the top of the Email details page for a Segment Email, with the Pending card showing the count of Contacts still to receive the Email.

|

.. vale on

* **Sent** - The number of Contacts that have received this Email, including both successful and failed sends, for the entire time period.
* **Read** - The number of Contacts that have read this Email, shown alongside the read percentage.
* **Queued** - The number of Contacts that have this Email queued to send based on their frequency rules.
* **Pending** - The number of Contacts that haven't yet received this Email. This card appears only for Segment Emails. Triggered Emails - those used in a Campaign rather than sent to a Segment - don't show the **Pending** card because Mautic schedules them differently or sends them immediately.

.. vale off

Email Drafts
============

Creating a draft Email
----------------------

.. vale on

Mautic allows the creation of Email Drafts using the 'Save as Draft' button in the Email editor.

This feature needs turning on by adding the configuration parameter ``email_draft_enabled`` to your ``local.php`` configuration file as detailed below.

.. code:: php

  'email_draft_enabled' => 1  

Once turned on, the 'Save as Draft' button appears on the Email edit interface.

.. image:: images/emails/save-draft.png
  :width: 400
  :alt: Screenshot showing the 'Save as Draft' button on the email edit page.

Only one Draft at a time can exist for any given Email. When working with a Draft, the 'Save as draft' button instead displays two buttons, 'Apply Draft' and 'Discard Draft'.

.. image:: images/emails/apply-draft.png
  :width: 400
  :alt: Screenshot showing the 'Apply Draft' and 'Discard Draft' buttons on the Email edit interface.

An Email Draft allows changes to the content of the Email only. Changes to the Subject, Internal Name, selected Segment, etc. apply to the original Email even when editing a Draft version of it. The Draft content exists separately from the original Email.

.. vale off

Previewing a Draft Email
------------------------

.. val on

An Email Draft may be previewed by appending ``/draft`` to the end of the Email preview URL. If an Email has a Draft version, a Draft Preview URL will be present on the Email details page below the regular Preview URL.

.. image:: images/emails/preview-draft.png
  :width: 400
  :alt: Screenshot showing the Preview Draft URL link on the Email edit interface.


Translations
============

When creating the Email, there is an option to assign a language and a translation parent. By selecting a translation parent, the current item is then considered to be a translation in the selected language of that parent item. If a Contact has a preferred language set, they receive the translated version in their preferred language if it exists. Otherwise, they receive the parent in the default language.

It's also possible to have translations of A/B test variants.

From Mautic 5.1 it's possible to preview A/B and Translation variants:

.. image:: images/emails/ab-translation-preview.png
  :width: 400
  :alt: Screenshot showing A/B and Translation preview

The rendered preview on the Email details page reloads automatically when you switch between variants and translations. For more information, see :ref:`Email content preview`.

.. vale off

Cloning Emails
==============

.. vale on

Cloning an Email creates an editable copy that you can adjust and save as a new Email. This is useful when you want to reuse the content and settings of an existing Email as a starting point.

There are two ways to clone an Email:

* **From the Email listing**:

  #. In the Email row, click the three-dots icon next to the checkbox to open the **Options** menu.
  #. Select **Clone**.

     |

     .. image:: images/emails/email_overview_clone.png
        :width: 800
        :align: center
        :alt: Options menu open on an Email row in the Email listing, with Clone highlighted.

     |

* **From the Email detail view**:

  #. Click the down arrow button next to **Schedule** to open the **Options** menu.
  #. Select **Clone**.

     |

     .. image:: images/emails/email_clone.png
        :width: 800
        :align: center
        :alt: Expanded menu next to the Schedule button on the Email detail view, with Clone highlighted.

     |

Either way, Mautic opens the copy in the Email editor with the original content and settings pre-populated. Adjust the copy as needed, then save it to create the new Email.

.. note::

   Cloning requires permission to create Emails. If you don't have the permission, the **Clone** option doesn't appear.

.. vale off

Clone with translations and variants
------------------------------------

.. vale on

If an Email has translations or A/B variants, cloning the entire group in one step is possible using **Clone with translations and variants**.

To clone an Email with its translations and variants:

#. Click the parent Email to view the details.
#. Click the down arrow button next to **Schedule** to open the **Options** menu.
#. Select **Clone with translations and variants**.

   |

   .. image:: images/emails/email_clone_translations_variants.png
      :width: 800
      :align: center
      :alt: Expanded dropdown next to the Schedule button on the Email detail view with the Clone with translations and variants option highlighted.

   |

#. Click **Clone with translations and variants** in the confirmation dialog.

After confirmation, Mautic creates new Unavailable copies of:

* The parent Email
* All translation children
* All A/B variant children
* All translations of A/B variants

Each cloned Email has ``(copy)`` appended to its name and you can edit it independently. The cloned group maintains the same translation and variant structure as the original.

.. note::

   The **Clone with translations and variants** option is only available for parent Emails - not for translation children or variant children.

.. vale off

Sending test Emails to yourself
===============================

Use **Send tests to me** to review several Emails without opening each one. Mautic sends one test of each selected Email to the Email address of your Mautic User. The tests use sample Contact details to fill Contact tokens, add ``[TEST]`` to the start of the subject line, and don't count toward the Email's send statistics. This action is available only from the Email listing.

#. In the Email listing, select the checkbox of each Email you want to test.

   |

   .. image:: images/emails/send_tests_to_me_select.png
      :width: 800
      :alt: Email listing with the checkboxes of two selected Emails highlighted

   |

#. In the selection bar at the top of the table, click the three-dots icon to open the **Options** menu, then select **Send tests to me**.

   |

   .. image:: images/emails/send_tests_to_me_options.png
      :width: 800
      :alt: Email listing with two Emails selected, the Options menu open, and the Send tests to me option highlighted

   |

#. In the confirmation dialog, review the destination address, then click **Send tests to me**.

   |

   .. image:: images/emails/send_tests_to_me_dialog.png
      :width: 400
      :alt: Send tests to me confirmation dialog with the destination address and the Send tests to me button highlighted

   |

Mautic shows how many tests it sent and to which address, for example, '2 test emails were sent to admin@example.com.' If a test fails to send, Mautic names the Email in an error message, such as 'A test of “Welcome Email” could not be sent.'

If your Role doesn't allow you to view a selected Email, Mautic doesn't send its test and shows the error 'You do not have access to the requested area/action.' If Mautic can't find a selected Email, it shows the error 'No email with an id of {id} was found!' In both cases, Mautic still sends tests of the other selected Emails.

.. vale on

.. note::

   Test Emails go to a Mautic User rather than a Contact, so trackable links and the unsubscribe link behave differently. See :ref:`Email link tracking` and :ref:`Unsubscribe link doesn't work` sections for details.

.. vale off

Sending an example Email
========================

.. vale on

The **Send example** action sends a test copy of the Email to a recipient you choose, directly from the Email listing. The same action is also available from the Email detail view.

#. In the Email row, click the three-dots icon next to the checkbox to open the **Options** menu.
#. Select **Send example**.
#. In the modal, review or enter the recipient Email addresses and optionally choose a Contact, then confirm to send the example Email. Selecting **Cancel** closes the modal without sending anything.

.. note::

   Example Emails go to a Mautic User rather than a Contact, so trackable links and the unsubscribe link behave differently. See :ref:`Email link tracking` and :ref:`Unsubscribe link doesn't work` for details.

Base64 encoded images
=====================

It's possible to encode all images in the Email text as base64. It attaches the image inside the Email body. It has several implications:

.. image:: images/emails/base64-images.jpg
  :width: 400
  :alt: Screenshot showing Base64 settings for images in Emails

- The main idea with this option is that most of the Email clients display the images directly, without the need to allow images.
- Some Email clients like GMail require the approval to display Base64 encoded images due to the tracking pixel being an image, and won't display the Base64 encoded images as a result. See the next paragraph for possible solution.
- The Email body increases significantly if the Email contains many and/or large sized images. Some Email clients like GMail "clip" such messages and won't display it directly.

.. _Email tokens:

Tokens
======

Mautic allows the use of tokens in Emails which gives the marketer the possibility to integrate a number of Contact fields in your Emails. These can be easily placed within your Emails and are automatically replaced with the appropriate text once sent.

Check the :doc:`/configuration/variables` documentation for a list of all the available default fields.

.. vale off

Tokenized From addresses
------------------------

.. vale on

Mautic allows you to use Contact field tokens in the **From address** and **From name** fields. This makes Emails appear as though they're coming from a Contact-specific sender, such as their assigned Company.

You can use tokens in:

* The **Name to send mail as** and **Email address to send mail from** fields in the system-wide **Email Settings**
* The **From Name** and **From Address** fields on an individual Email's **Advanced** tab

For example, to send Emails from the Contact's Company:

.. code-block:: php

   {contactfield=companyname|Default Name}
   {contactfield=companyemail|info@default.com}

The token format follows the standard Contact field syntax. You can include an optional default value after the ``|`` character. If Mautic can't resolve the token to a value, it uses the default value instead.

.. note::

   The Contact field used in the Email address must contain a valid Email address. If using a Custom Field, ensure it's configured as an Email field type to guarantee proper validation.

Sender resolution hierarchy
~~~~~~~~~~~~~~~~~~~~~~~~~~~

When sending Emails, Mautic determines the **From address** using the following priority order:

#. **Tokenized Email Advanced From** - If the Email's **Advanced** tab has a **From address** with a Contact field token, and that token resolves to a valid value for the Contact, Mautic uses that address.
#. **Owner sender** - If you enable **Mailer is owner** and the Contact has an assigned owner, Mautic uses the owner's Email address.
#. **Plain Email Advanced From** - If the Email's **Advanced** tab has a standard Email address, without tokens, Mautic uses that address.
#. **System default sender** - Mautic falls back to the system default from **Email Settings**. If the system default contains tokens, Mautic resolves them. If token resolution fails, Mautic uses the token's default value.

This hierarchy ensures Emails always have a valid sender while allowing personalization when Contact data is available.

.. _reply-to resolution hierarchy:

``Reply-To`` resolution hierarchy
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Just as it resolves the From address, Mautic determines the ``Reply-To`` header for queued and batch Email sends - such as Campaign Emails and Segment broadcasts - using the following priority order:

#. **Email Reply to address** - If the Email's **Advanced** tab has a **Reply to address**, Mautic uses that address.
#. **Contact Owner address** - If you enable **Use owner as mailer**, Mautic uses the Contact Owner's Email address for each owner group in the batch.
#. **Email From address** - If you haven't configured a global ``reply-to`` in **Email Settings**, Mautic uses the Email's **From address**.
#. **System fallback** - Mautic falls back to the global **Reply to address** in **Email Settings**, or the system From address when that's blank.

This means replies to queued Emails route back to the Contact Owner when you send as the Owner, matching how Mautic already resolves the From address.

Default value
-------------

A token can have a default value for cases when the Contact doesn't have the value known. You must specify the default value after a ``|`` character, for example:

.. code-block:: php

    Hello {contactfield=firstname|friend}

The ``|friend`` tells Mautic to use 'friend' if there is no first name present in the Contact field.

Encoded value
-------------

It's possible to encode values used in a token using the following syntax:

.. code-block:: php

    Hello {contactfield=firstname|true}

The ``|true`` tells Mautic to encode the value used, for example in URLs.

Date formats
------------

To use custom date fields in tokens, use the following format:

.. code-block:: php

    {contactfield=DATEFIELDALIAS|datetime}
    {contactfield=DATEFIELDALIAS|date}
    {contactfield=DATEFIELDALIAS|time}

The date outputs in a human-readable format, configured in the settings in your Global Configuration > System Settings under 'Default format for date only' and 'Default time only format'.

Label modifier for select and boolean fields
--------------------------------------------

For select and boolean field types, you can display the human-readable label instead of the stored value by using the ``|label`` modifier:

.. code-block:: php

   {contactfield=select_alias|label}
   {contactfield=bool_alias|label}

This is particularly useful when these fields contain technical values, but you want to show user-friendly labels in your Emails. For instance:

* A country selection field storing ``us`` can display ``United States``
* A boolean field storing ``1`` can display ``Yes``

The modifier also works with Company fields:

.. code-block:: php

   {contactfield=company_select_alias|label}
   {contactfield=company_bool_alias|label}

Tokens in link URLs
-------------------

You can place Contact field and Owner field tokens inside a link's URL in your Email, not just in the body text. Mautic resolves the token to the Contact's value when they click the link, so each recipient goes to a personalized destination.

For example, if you add this link to an Email:

.. code-block:: html

   <a href="https://blog.example.com/author/{ownerfield=firstname}/">Read more</a>

Mautic redirects a Contact whose Owner's first name is 'Alex' to ``https://blog.example.com/author/Alex/``.

Owner field tokens resolve to the field value of the Contact's assigned Owner, who is a Mautic User. The available Owner field tokens are ``{ownerfield=firstname}``, ``{ownerfield=lastname}``, ``{ownerfield=email}``, ``{ownerfield=position}``, and ``{ownerfield=signature}``. See :doc:`/configuration/variables` for the full list of tokens.

.. note::

   .. vale off

   * Mautic resolves link URL tokens when the Contact clicks the link, so this only applies to tracked links. If you turn off tracking for a link, Mautic doesn't resolve the tokens in its URL.
   * Mautic doesn't add the Contact's details to link URLs when the click comes from a visitor who sends a Do Not Track or Global Privacy Control signal, because that would send their details to another site. Instead, Mautic replaces each Contact field token with its default value, or with an empty string if the token has no default, and leaves Owner field tokens in the URL as written. For example, ``{contactfield=firstname|there}`` becomes ``there``. A link that relies on an Owner field token can therefore break for these visitors. For details, see :ref:`Clicks from visitors Mautic doesn't track<clicks from visitors Mautic doesn't track>`.
   * If the Contact has no Owner, or the Owner field is empty, Mautic replaces the token with an empty string. This can produce a malformed URL, such as ``https://blog.example.com/author//``. Account for missing Owner values when you build link URLs with Owner field tokens.

   .. vale on

Contact replies
===============

To make use of monitoring replies from Contacts, you must have access to an IMAP server **other than Google or Yahoo** as they overwrite the return path, which prevents this feature from working.

.. note::
  To use the Monitored Email feature you must have the PHP IMAP extension enabled - most hosts already have this turned on.

#. Configure all Mautic sender/reply Email addresses to send a copy to one single inbox - most Email providers support this feature in their configuration panel.

.. note::
  It's best to create an Email address specifically for this purpose, as Mautic reads each message it finds in the given folder.

#. Go to the Mautic configuration and set up the inbox to monitor replies.

.. image:: images/emails/contact-replies-imap-folder.png
  :width: 400
  :alt: Screenshot showing IMAP mailbox setting for reply monitoring

#. To fetch and process the replies, run the following Cron command:

``php path/to/mautic/bin/console mautic:email:fetch``

Usage
-----
Contact replies within Campaigns function as decision after an Email Send action, to take further action based on whether the Contact has replied to the Email. Mautic tries to read the inbox, parse messages, and find replies from the specified Contact. The Contact, when matched with an incoming reply, proceeds down the positive path immediately after the reply detection.


.. image:: images/emails/contact-replies-campaign-decision.png
  :width: 400
  :alt: Screenshot showing Contact replies Campaign action

.. _mailer as owner:

.. vale off

Mailer as Owner
***************

.. vale on

This feature allows Mautic to automatically personalize Emails sent to a Contact who has an owner (Mautic User) assigned to them. This feature changes the from Email, from name and signature by changing the default setting to the Mautic Contact owner's User setting.

.. vale off

Sending from the Contact owner
==============================

.. vale on

#. Open the Admin menu by clicking the cog icon in the top right corner.
#. Select the Configuration menu item.
#. Select the Email Settings tab.
#. Switch the Mailer is owner to Yes.
#. Save the configuration.

Overriding the mailer as owner setting
======================================
It's possible to override the global setting on a per-Email basis.

There is a switch under the advanced settings of the Email, which allows you to decide whether to take the global mailer as owner setting, or the specified from address, into account.

.. image:: images/emails/mailer-as-owner-switch.png
  :width: 400
  :alt: Screenshot showing mailer as owner switch

If set to Yes, the global setting takes precedence.

If set to No, Mautic uses the address and name supplied in the Email 'From' fields.

.. vale off

.. _send to unsubscribed Contacts:

Send to unsubscribed contacts
*****************************

The **Send to unsubscribed contacts** toggle allows you to send Emails to Contacts who have unsubscribed from your communications. This feature is available in the **Advanced** tab for both Template and Segment Emails.

.. vale on

Use this option for truly transactional communications that Contacts must receive regardless of their subscription status, such as:

* Terms and conditions updates
* Legal notifications
* Account-related communications
* Service announcements

Enabling the toggle
===================

.. vale off

#. Open the Email you want to edit.
#. Click the **Advanced** tab.
#. Set **Send to unsubscribed contacts** to **Yes**.
#. A warning message appears asking you to confirm this action, as sending Emails to unsubscribed Contacts may have legal implications.
#. Confirm to enable the setting, then save the Email.

.. vale on

.. warning::

   **In many countries, sending marketing Emails to Contacts who have unsubscribed is illegal.** This feature exists solely for genuinely transactional communications such as receipts, password resets, legal notices, and account updates—not marketing content.

   .. vale off

   Misusing this feature to send marketing or promotional Emails to unsubscribed Contacts can result in serious legal consequences, including fines and penalties under data protection regulations such as the General Data Protection Regulation - GDPR, the Controlling the Assault of Non-Solicited Pornography And Marketing Act - CAN-SPAM Act, or Canada's Anti-Spam Legislation - CASL.

   .. vale on

.. vale off

.. note::

   Enabling this toggle requires the **Send to unsubscribed contacts** Email permission assigned to your Role. See :ref:`Setting Role permissions <setting granular permissions>` for details on configuring permissions.

.. vale on

Frequency rules behavior
========================

.. vale off

The **Send to unsubscribed contacts** setting configured in the Email's Advanced tab determines whether an Email counts towards the Contact's :doc:`frequency rules </contacts/frequency_rules>` limits.

* When you set **Send to unsubscribed contacts** to **No**, the Email counts towards the Contact's frequency rule limits. If a Contact has reached their limit, Mautic postpones the Email until the limit resets.
* When you set **Send to unsubscribed contacts** to **Yes**, the Email doesn't count towards frequency rule limits. Mautic delivers important transactional communications regardless of how many other Emails the Contact has received.

.. vale on

Signatures
**********

Setting a signature happens in two places:

#. The default signature is in the **Configuration** > **Email Settings** tab. The default text is:

   .. code-block:: html

      Best regards,<br/>|FROM_NAME|.

   Mautic replaces the ``|FROM_NAME|`` token with the name defined in the Email Settings tab.

   Mautic uses this signature when the Email doesn't have **Use owner as mailer** enabled.

#. Each Mautic User can configure their own signature in their account settings. Mautic uses this signature when the Email has **Use owner as mailer** enabled and the Contact has an owner assigned.

   .. important::

     For the ``{signature}`` token to use the owner's signature, you must enable **Use owner as mailer** in the Email's advanced settings. Enabling only the global **Mailer is owner** setting in Configuration isn't sufficient.

     If the owner hasn't configured a signature, the ``{signature}`` token resolves to empty when you enable owner-as-mailer.


.. note::

   .. vale off

   When a User sends an Email directly from a Contact's profile, Mautic uses the logged-in User's signature with the 'From' name and email address specified in the **Send email** form, not the Contact owner's signature. Mautic pre-fills these values with those of the logged-in User.

   .. vale on

   This applies regardless of whether the Contact has a different owner assigned, or no owner at all. The same behavior applies when sending test Emails.

.. vale off

Using the Email signature
=========================

.. vale on

Marketers can place the signature into an Email using the ``{signature}`` token.

.. vale off

Tracking Opened Emails
**********************

.. vale on

Mautic automatically tags each Email with a tracking pixel image. This allows Mautic to track when a Contact opens the Email and execute actions accordingly. Note that there are limitations to this technology - the Contact's Email client supporting HTML and auto-loading of images, and not blocking the loading of pixels. If the Email client doesn't load the image, there's no way for Mautic to know the opened status of the Email.

By default, Mautic adds the tracking pixel image at the end of the message, just before the ``</body>`` tag. If needed, one could use the ``{tracking_pixel}`` variable within the body content token to have it placed elsewhere. Beware that you shouldn't insert this directly after the opening ``<body>`` because this prevents correct display of pre-header text on some Email clients.

It's possible to turn off the tracking pixel entirely if you don't need to use it, in the Global Settings.

.. vale off

Tracking links in Emails
========================

.. vale on

Mautic tracks clicks on each link in an Email, with stats displayed at the bottom of each Email detail view under the ``Click Counts`` tab. You can sort tracked links by clicking the ``Click Count`` column header. The first click sorts highest to lowest, and a second click reverses the order. This helps you identify which links get the most engagement.

You can turn off tracking for a certain link by adding the ``data-mautic-disable-tracking="true"`` HTML attribute.

For example:

.. code-block:: html
  
  <a href="https://mautic.example.com/" data-mautic-disable-tracking="true">Non tracked link</a>

.. note::

   Use ``data-mautic-disable-tracking="true"`` for both Segment and Template Emails. Mautic deprecated the legacy ``mautic:disable-tracking`` attribute and removes it in Mautic 8.0. Once removed, the legacy attribute no longer disables link tracking, so update any Segment or Template Emails that still use it to ``data-mautic-disable-tracking="true"``.

Clicks from visitors Mautic doesn't track
*****************************************

.. vale off

Mautic counts clicks through tracked links in Emails and Text Messages from visitors who send a Do Not Track or Global Privacy Control signal, even though it doesn't track those visitors. These clicks add to the link's **Clicks** count, but not to **Unique Clicks**, because Mautic can't tell whether the visitor clicked the link before. Mautic redirects the visitor to the link's URL as usual, but to respect their privacy it doesn't:

.. vale on

* Record the click for a Contact or in the Contact's activity history
* Store an IP address or set tracking cookies such as ``mtc_id`` and ``mautic_device_id``
* Replace Contact field tokens in the link's URL with the Contact's details. A Contact field token uses its default value instead, or an empty string if it has no default. Owner field tokens stay in the URL as written.

Mautic only counts these clicks when the link still carries the tracking information it added when it sent the message. If that information is incomplete or invalid, for example because someone copied only part of the link, Mautic redirects the visitor without counting the click. If the information is missing entirely, Mautic also doesn't count the click, and it leaves the link's Contact field tokens in the URL as written instead of replacing them with their default values.

Mautic doesn't count clicks from bots, from IP addresses excluded from tracking, or from ``HTTP HEAD``, prefetch, and prerender requests, because these requests don't come from a person opening the link. It also doesn't count a click that a User makes while logged in to Mautic, so testing your own links while logged in doesn't change the counts. For details, see :ref:`Automatic tracking filtering<automatic tracking filtering>`.

Link click counts are aggregate analytics. If you set **Record aggregate analytics** to **No** in the :ref:`Mautic tracking settings`, Mautic stops adding to the **Clicks** and **Unique Clicks** counts for every click, including clicks from tracked Contacts. Mautic still records clicks from tracked Contacts on the Contact and in the Contact's activity history.

Link validation
***************

.. vale off

When you save an Email, Mautic validates every link it contains. If a link's ``href`` uses an invalid format - for example ``://example.com``, which has no scheme - Mautic blocks the save and shows an error such as 'The email contains an invalid URL: ://example.com'.

A link is valid when its ``href``:

* Uses one of these seven schemes: ``http``, ``https``, ``ftp``, ``ftps``, ``mailto``, ``tel``, or ``sms``
* Is an anchor link that starts with ``#``
* Is a Mautic token such as ``{unsubscribe_url}``

.. vale on

Unsubscribing
*************

Mautic has a built in means of allowing a Contact to unsubscribe from Email communication. You can insert various tokens into your Email to provide unsubscribe options at your desired location:

.. vale off

- ``{unsubscribe_text}``: inserts a sentence with a link instructing the Contact to click to unsubscribe.
- ``{unsubscribe_url}``: inserts the URL to the Preference Center when you activate it, or to the unsubscribe page if you don't. When the Contact clicks the link, they first confirm their Email address, described later in this section.
- ``{resubscribe_url}``: inserts the URL to the resubscribe page regardless of whether there's a preference centre in use. It resubscribes the Contact. Useful for double opt out Campaigns. As with unsubscribe links, the Contact confirms their Email address first, described later in this section.
- ``{dnc_url}``: inserts the URL to unsubscribe from all Marketing Messages when you activate the preference center.

.. vale on

The unsubscribe URL token inserts the URL into your custom written instructions. 

For example:

.. code-block:: html

        <a href="{unsubscribe_url}" target="_blank">Manage your email preferences</a>
        <a href="{dnc_url}" target="_blank">Unsubscribe from all emails</a>

You can find the configuration of the unsubscribe text in the global settings.

.. vale off

Mautic resolves the ``{unsubscribe_url}``, ``{unsubscribe_text}``, and ``{resubscribe_url}`` tokens to a validation page rather than executing the action immediately. When a Contact clicks the link they first land on a 'Confirm your email address' page and must type the Email address Mautic sent the message to. Mautic completes the unsubscribe or resubscribe only if the entered Email address matches. The Contact's Email address is no longer embedded in the link itself, which protects against leaked or forwarded links. The confirmation step also blocks bot-triggered unsubscribes: some Email inbox providers run bots that open every link in a message to scan it, so before this page such a bot could silently unsubscribe the Contact just by opening the link. Because someone has to confirm the Email address, a bot can't complete the action. If the entered address doesn't match, Mautic shows the error 'This email address does not match the email address that was used to generate this link.' and makes no change.

This validation step is on by default and you can turn it off with the **Require email validation for unsubscribe** setting in **Email Settings**, documented in :doc:`/configuration/settings`.

.. note::

   Links in Emails sent by older versions of Mautic no longer unsubscribe or resubscribe automatically on click. If Mautic still has a record of that send, it redirects the Contact to the same confirmation page. If it doesn't, an unsubscribe link shows a 'Record not found.' message, and a resubscribe link shows a page-not-found error - ``HTTP 404``.

.. vale on

Online version
**************

Mautic also enables the hosting of an online version of the Email sent. To use that feature, simply add the following as URL on text to generate the online version link ``{webview_url}``.

For example:

.. code-block:: html

    <a href="{webview_url}" target="_blank">View in your browser</a>

Forward a copy
**************

When a Contact forwards an Email from their mail client, the forwarded message still contains their personal links. Whoever receives it can unsubscribe the Contact, and their opens and clicks count as the Contact's. To let Contacts share an Email without their personal links, add one of these tokens to the Email:

.. vale off

* ``{forward_text}`` - inserts a link with the text 'Forward this email'. To change the text, edit the **Text for the {forward_text} token** setting, described in :doc:`/configuration/settings`.
* ``{forward_url}`` - inserts only the forward link, for use in your own link or button.

.. vale on

For example:

.. code-block:: html

    <a href="{forward_url}">Send this Email to a colleague</a>

Only Emails that contain one of these tokens have a copy, so Contacts can't forward a copy of any other Email. A token in Dynamic Content counts only when the Email also contains that Dynamic Content's own token, such as ``{dynamiccontent="Dynamic Content 1"}``. Every variant of that Dynamic Content counts. If only the Contacts who match one variant get the link, the copy still opens for whoever they forward it to.

.. warning::

   Adding ``{forward_text}`` or ``{forward_url}`` to an Email makes that Email readable by anyone with the link to its copy, whatever the Email's public preview setting is. The link doesn't expire, and the copy always shows the Email's current content. Before you reuse the Email for content that shouldn't be public, withdraw the copy as described at the end of this section.

.. vale off

When the Contact selects the link, their mail client opens a new message with a link to a copy of the Email. By default, the subject is 'Fwd:' followed by the Email's subject, and the text is 'I thought you might like this email:' followed by the link. The Contact adds the addresses and sends the message from their own mail client, so Mautic doesn't send anything and doesn't learn who receives it. To change the subject and text for Emails in a given language, use the forwarded message settings in :ref:`Message settings`.

.. vale on

The link only works when the Contact's browser or device has a mail client set up to open Email links. Without one, selecting the link does nothing.

The copy opens in a browser, and its link is the same for every recipient of the Email. It has nothing that acts on or identifies the original Contact:

* It has no unsubscribe, resubscribe, or Do Not Contact links. If you use ``{unsubscribe_url}``, ``{resubscribe_url}``, or ``{dnc_url}`` in your own link, such as ``<a href="{unsubscribe_url}">Unsubscribe</a>``, the copy leaves out the whole link, including its text. It also leaves out one ``|`` separator next to the link.
* It has no tracking pixel and no trackable links. Links go straight to their destination and keep the Email's UTM tags. Opening the copy or clicking its links doesn't add anything to the Contact's history.
* Contact field tokens show their default value, such as ``Friend`` in ``{contactfield=firstname|Friend}``, or nothing when the token has no default. A token that formats its value, such as ``{contactfield=date_added|date}`` or ``{contactfield=country|label}``, is empty. Contact field tokens in link URLs also show their default value. Contact Owner tokens are empty, and Dynamic Content shows its default content. In the subject of the new message, Contact field tokens show their default value. The subject leaves out other tokens, such as Contact Owner tokens.
* ``{webview_url}`` and ``{webview_text}`` link to the copy itself.

Search engines don't index the copy. Mautic builds it from the Email's current content, so a copy opened after you edit the Email shows your edits.

To withdraw the copy, remove the ``{forward_text}`` and ``{forward_url}`` tokens from the Email and its Dynamic Content, or set **Active** to **No** in the Email's settings. The copy's link then shows a not-found error.

Bounce management
*****************

Mautic provides a feature which allows monitoring of IMAP accounts to detect bounced Emails and unsubscribe requests.

Note that Mautic makes use of "append" Email addresses. The return-path or the list-unsubscribe header uses something like ``youraddress+bounce_abc123@example.com``. The bounce or unsubscribe allows Mautic to determine what type of Email it's when it examines the inbox through IMAP. The ``abc123`` gives Mautic information about the Email itself, for example which Contact it was it sent to, what Mautic Email address it originated from, etc.

Some Email services overwrite the return-path header with that of the account's Email (GMail, Amazon SES). In these cases, IMAP bounce monitoring won't work.

Elastic Email, SparkPost, Mandrill, Mailjet, SendGrid and Amazon SES support Webhook callbacks for bounce management. See below for more details.

.. vale off

Monitored inbox configuration
=============================

.. vale on

To use the Monitored Email feature you must have the PHP IMAP extension enabled (most shared hosts already have this turned on).  Go to the Mautic configuration and fill in the account details for the inbox(es) you wish to monitor.

.. image:: images/bounce_management/asset-monitored-inbox-settings.png
  :width: 400
  :alt: Screenshot showing IMAP mailbox setting for reply monitoring

It's possible to use a single inbox, or to configure a unique inbox per monitor.

To fetch and process the messages, run the following command:

.. code-block:: shell
  
  php /path/to/mautic/bin/console mautic:email:fetch

Note that it's best to create an Email address specifically for this purpose, as Mautic reads each message it finds in the given folder.

If sending mail through GMail, the Return Path of the Email is automatically rewritten as the GMail address. It's best to use a sending method other than GMail, although Mautic can monitor a GMail account for bounces.

If you select an Unsubscribe folder, Mautic also appends the Email as part of the "List-Unsubscribe" header. It then parses messages it finds in that folder and automatically unsubscribe the Contact.

Webhook bounce management
=========================

Since Mautic 5 all the Email transports use the same Webhook - sometimes called callback - URL: ``https://mautic.example.com/mailer/callback``. Please follow the documentation for the specific Email transport you've installed to get more information about the Webhook configuration.


.. vale off

Create a Segment with bounced Emails
=====================================

.. vale on

This isn't required, but if you want to be able to select the Contacts with bounced Emails easily - for example to delete all bounced Contacts - create a Segment with bounced Emails.

1. Go to Segments > New.
2. Type in the Segment name. For example Bounced Emails.
3. Select the Filters tab.
4. Create new Bounced Email equals Yes filter.
5. Wait for the ``bin/console mautic:segments:update`` command to be automatically triggered by a Cron job or execute it manually.
6. All Contacts with bounced Emails should appear in this Segment.

Troubleshooting Emails
**********************

.. vale on

Email open tracking
===================

Mautic tracks Email opens using a tracking pixel. This is a 1 pixel GIF image in the source code of Email messages sent by Mautic.

When a Contact opens an Email using an Email client like Outlook, Thunderbird, or GMail, the client tries to load the images in it. The image load request is what Mautic uses to track the Email open action.

Some Email clients have auto loading images turned off, and Contacts have to selectively "Load Images" inside an Email message. Some automatically open all images before delivering the Email to the Contact.

If the images aren't loaded for this reason or another, or if they're opened automatically before sending the Email on to the Contact, Mautic doesn't know about the open action. Therefore, Email open tracking isn't very accurate.

Email link tracking
===================

Before sending an Email, Mautic replaces all links in the Email with links back to Mautic including a unique key. If the Contact clicks on such a link, the link redirects the Contact to Mautic, which then tracks the click action and redirects the Contact to the original location. It's fast, so the Contact doesn't usually notice the additional redirect.

If the Email click doesn't get tracked, make sure that:

1. Your Mautic server is on an accessible URL. 
2. You sent it to an existing Contact via a Campaign or a Segment Email. Emails sent by the Send Example link, direct Email from the Contact profile, or Form submission preview Emails won't replace links with trackable links.
3. Make sure the URL in the href attribute is absolute and valid. It should start with ``http://`` or ideally ``https://``.
4. You've opened the link in a incognito browser (not in the same session where you're logged into Mautic)
5. Check if Mautic replaced the link in the Email with a tracking link.

Unsubscribe link doesn't work
=============================
The unsubscribe link **doesn't work in test Emails**.

This is because Mautic sends test Emails to a Mautic User and not to a Mautic Contact.

Mautic Users can't unsubscribe and therefore the unsubscribe link looks like this: ``https://mautic.example.com/|URL|``. However, the link **does** work correctly when you send the Email to a Contact.

Best practice is to create a Segment with a small number of Contacts to receive test Emails - for example, yourself - which ensures that you can fully test features such as unsubscribe behaviour.
