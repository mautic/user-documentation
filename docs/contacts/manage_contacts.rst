.. vale off

Managing Contacts
#################

.. vale on

The manage Contacts page is the main interface through which you can view and interact with your Contacts - both visitors and standard Contacts.

.. vale off

Searching for Contacts
**********************

.. vale on

You can search within a Segment using the box at the top of the list, or order Contacts by using the table headings - click the relevant table heading.

.. image:: images/contacts-search.jpeg
    :align: center
    :alt: Screenshot of Contact Search

|

The search box allows many different search types and follows the same search process and variables as found in all other search layouts.

.. vale off

Filtering Contacts with Quick filters
=====================================

.. vale on

Use **Quick filters** to narrow the Contacts list without typing search commands.

#. Go to **Contacts**.

#. Next to the search box, click the **Quick filters** button - the funnel icon.

   |

   .. image:: images/contacts-quick-filters-button.png
      :align: center
      :alt: Contacts list with Contacts highlighted in the main menu and the Quick filters funnel icon highlighted next to the search box

   |

#. Select the filters you want, then click **Apply selected**.

   |

   .. image:: images/contacts-quick-filters-apply-selected.png
      :align: center
      :alt: Open Quick filters panel with the Unsegmented filter selected under Others and the Apply selected button highlighted

   |

The following filters are available:

.. vale off

* **My items** - Contacts assigned to you. Adds the ``is:mine`` command.

* **Unowned** - Contacts that aren't assigned to any User. Adds the ``is:unowned`` command.

* **Unsegmented** - Contacts that aren't in any Segment. Adds the ``is:unsegmented`` command. Contacts that you removed manually from a Segment don't count as members of that Segment.

* **Do Not Contact** - Contacts marked as Do Not Contact on any Channel. Adds the ``dnc:any`` command.

.. vale on

Use **Unsegmented** to find Contacts that no Segment-based Campaign or Segment Email reaches, so you can add them to a Segment. To show only Contacts that belong to at least one Segment, search for ``!is:unsegmented``.

For the full list of search commands, see :doc:`Searching Mautic </search/search_operators>`.

.. vale off

Working with Contacts
*********************

.. vale on

Quick add
=========

.. image:: images/contact-quick-add.png
    :align: center
    :alt: Screenshot of Contact Quick Add

|

Quick Add is a short Form with the fields you deem most important. To display fields in the **Quick Add** Form, make them available on short Forms in the Custom Fields configuration.

You can add the Contact through the New Contact Form and include much more detail, but for quick entry this is the easiest and fastest way to get the Contact into the system.

Select **Save & New** to save the Contact and immediately open a fresh Quick Add Form for the next Contact.

.. vale off

Add new Contact
===============

.. vale on

.. image:: images/contact-manual-add.png
    :align: center
    :alt: Screenshot of Contact Manual Add

|

This opens the new Contact screen, where you can enter all the information you have about the Contact. It also displays all available Contact fields when creating a new Contact. 

Use the tabs at the top to populate existing Custom Fields and social network profiles. 

.. note:: 

    Before you start adding Contacts, you may need to add :doc:`custom fields</contacts/custom_fields>` to capture all the information you require.

.. vale off

Importing Contact lists
=======================

.. vale on

Mautic offers the ability to import Contacts from other sources via CSV file - this is a great way to get up and running quickly if you need to import a lot of Contacts at once.

Read more about importing Contacts in :doc:`/contacts/import_contacts`.

.. vale off

Exporting Contact lists
=======================

.. vale on

Mautic supports exporting Contact lists in CSV and Excel formats.

* **Export to CSV** - Sends a downloadable link containing the CSV file of the Contact list to the Email address on your Mautic User profile.

.. note:: 

    This feature currently supports the export of a maximum of one million Contacts. After clicking the link in the Email, Users must log into Mautic via the login screen. Users must login as the same authorized User that received the Email, after which the file download commences. Once downloaded, Users can share the file with other non-Mautic Users.

* **Export to Excel** - Exports Contact lists to Excel directly from the system.

.. vale off

Editing Contacts
================

.. vale on

To edit a Contact, click the name of the Contact - or the IP address if the visitor is anonymous - to open the Contact screen.

From this screen, you can view the recent events and any notes saved against the Contact.

To edit the Contact, click the '**edit**' button on the top-right menu.

Managing duplicates
===================

When Mautic tracks a Contact's actions - such as page hits or Form submissions - Contacts are automatically merged based on their unique identifiers, which are:

* Email - *or any other Contact field you mark as unique identifier*

* Cookie

Mautic merges all actions to the Contact with the same cookie or creates a new cookie if it knows the unique ``device_id``.

If a Contact sends a Form with an Email address, it merges the submission with the Contact having the same Email address. This happens even if the IP address or the cookie matches another Contact.

So, Mautic takes care of duplicate Contacts created by the event tracking. You can, however, still potentially create a duplicate Contact via the Mautic administration. As of Mautic 2.1.0, Mautic notifies you if there's already a Contact with the same unique identifier.

``AND`` is the default operator to find duplicates by unique identifiers. You can choose to use the ``OR`` operator in the Contact Merge :doc:`Settings configuration</configuration/settings>`.

.. image:: images/contact-duplicates-operator-configuration.png
    :align: center
    :alt: Screenshot of Contact duplicates

|

Batch changes
=============

You can use this feature to quickly update large volumes of Contacts, but if you need to change more than a few hundred Contacts at a time, it's better to use a Campaign - for example, add the Contacts to a Segment, then run a Campaign to trigger the change.

To apply changes to several Contacts at once, select the checkboxes next to the Contact names. A selection bar appears at the top of the table, showing **Delete selected**, **Export to CSV**, and a three-dot icon for more options.

.. image:: images/batch_actions.png
   :align: center
   :alt: Contacts list with two Contacts selected and the three-dot batch actions menu open, listing options such as Change Campaigns, Export to Excel, and Find and Replace.

You can find the following options:

.. vale off

* **Change Campaigns** - Allows you to add/remove the selected Contacts to/from Campaigns.

* **Change Categories** - Allows you to add/remove the selected Contacts to/from global Categories.

* **Change Channels** - Allows you to subscribe/unsubscribe the selected Contacts to/from communication Channels, such as Email and SMS, and also define frequency rules.

* **Change Owner** - Allows you to assign/unassign the selected Contacts to/from an owner. To remove the owner, choose **No owner** in the **Change Owner** form and save.

* **Change Segments** - Allows you to add/remove the selected Contacts to/from Segments. Note that if you add/remove a Contact to/from Segment manually, then Segment filters won't apply for them in that particular Segment.

* **Change Stages** - Allows you to add/remove the selected Contacts to/from a specified Stage.

* **Change Tags** - Allows you to add or remove multiple Tags across the selected Contacts in a single action. Selecting this option opens a dialog with 'Add tags' and 'Remove tags' fields, where you can select existing Tags or type a new one to create it inline. You see this option only when an administrator turns on the Tag Manager Plugin and grants your User the Contacts **Edit Own** or **Edit Others** permission together with the Tag Manager **View** permission.

* **Export to Excel** - Allows you to export selected Contacts to Excel.

* **Find and Replace** - Replaces a value in a chosen field across all selected Contacts.

   #. Choose the **Contact field** to update. Search or scroll to find it in the list.
   #. Enter the value to find in **Find value**.
   #. Enter the new value in **Replace with**.

  Find and Replace updates only Contacts that match the **Find value**. Both **Find value** and **Replace with** are case sensitive, so the value you enter must match the stored value exactly. For example, if you find and replace on the Country field, entering 'United states' or 'united states' changes nothing - you must enter 'United States'.

  .. note::

     To use **Find and Replace**, Users need these Role permissions under **Contacts**:

     * View permission - **View Own** or **View Others**
     * Edit permission - **Edit Own** or **Edit Others**

       Users with only **Edit Own** can update Contacts they own, and those with **Edit Others** can update any Contact.

* **Set Do Not Contact (DNC)** - Sets all selected Contacts as DNC for the Email Channel and allows you to enter a custom reason explaining why you unsubscribed them.

If you need to delete large numbers of Contacts, visit the :doc:`Segments</segments/manage_segments>` page.

.. vale off

Find and Replace for all Contacts
---------------------------------

.. vale on

To update every Contact that matches a specific Find and Replace value, you don't need to select any checkboxes. In the Contacts list table:

#. Click the gear icon at the top of the table to open **Options**.
#. Select **Find and Replace**.
#. Choose the **Contact field** to update. Search or scroll to find it in the list.
#. Enter the value to find in **Find value**.
#. Enter the new value in **Replace with**.

.. image:: images/contacts_find_and_replace_list_view.png
   :alt: Contacts list view with the gear icon menu open, showing the Find and Replace option

Case sensitivity and Role permission requirements are the same as for selected Contacts.

.. vale off

Individual Contact details
**************************

.. vale on

Each Contact has a detail page where you can see what Mautic knows about them.

Engagements chart
=================

The Engagements line chart display how active the Contact was in the past 6 months. Engagement is any action the Contact made. For example: page hit, Form submission, Email open and so on. The chart displays also the Points which the Contact received.

Image
=====

* **Gravatar** - If there's a :xref:`Gravatar` associated with the Contact's Email address, Mautic can show that photo on the Contact record. Mautic only loads Gravatar images after you set **Load profile images from Gravatar** to **Yes** in the :ref:`Privacy Centre settings<privacy centre settings>`. Until then, Contacts without a custom or social image show a default placeholder.

* **Custom** - To add a custom image file to a Contact, edit the Contact record and look for **Preferred profile image** under the image placeholder.

* **Social** - If you've enabled social Plugins and the record includes a social profile, you'll see options to pull in profile images.

History
=======

Event history tracks any engagements between Mautic and a Contact. Mautic groups events by day so you can scan activity quickly. Group headers display 'Today', 'Yesterday', or a formatted date, while individual events show only the time.

To find specific event types, search in the **Include events by source** text box. To exclude event types from the history, use **Exclude events by source**.

**Accessed from IP** - IP addresses which the Contact has opened or clicked Emails, visited your tracked pages, etc. from.

**Added through API** - Contact created through API.

**Asset Downloaded** - Lists which Assets a Contact downloaded from your Landing Pages or website. Combining this information with other data can help with analyzing what led a Contact to download the Asset. If you have deleted the Asset, the timeline displays ``Deleted asset`` without a link or preview.

**Campaign Action Triggered** - Actions within Campaigns that have already happened. For condition and decision events, expand the details to see evaluation results, including the field checked, operator used, comparison value, actual value, and whether the condition evaluated to yes or no.

**Campaign Event Scheduled** - Actions within Campaigns which take place in the future. Expand the details to see the event's scheduled date and time. Click the clock icon to reschedule the event, or click **X** to cancel the event. A warning icon means an execution error on the first try caused a rescheduling of the event.

**Campaign Membership Change** - Changes to which Campaign a Contact is a part of.

**Contact Created** - This is the first event, showing the date and time the Contact first entered your database - either as a known or anonymous Contact.

**Contact Created By Source** - The source from which the Contact originated.

**Contact Identified** - The date and time of Contact identification, moving the Contact from an anonymous to a known Contact.

**Contact Identified By Source** - How the Contact became identified.

**Do Not Contact** - The date and time the Contact unsubscribed from your messaging on a particular Channel.

**Dynamic Content sent** - When the Contact has a Dynamic Content slot pushed to them through a Campaign action.

**Email Failed** - If an Email to the Contact returns back as the Email address being an invalid address or the Email being undeliverable, Mautic displays an Email failed event with the internal name of the Email shown.

**Email Read** - The date and time when a specific Email was first read. If the Contact opens the Email multiple times, expanding details on the event type displays the additional opens.

.. note:: 

    To avoid performance issues, Mautic has a limit of displaying a maximum of 1,000 **Email Read** event details.

**Email Replied** - If a Contact replies to an Email sent through Mautic, the reply displays on the Contact record with this event type. To see this, you must have the **Contact Replies** inbox configured in **Settings** > **Configuration** > **Email Settings**.

**Email Sent** - When sending a specific Email to a Contact, Mautic lists the internal name of the Email and the time & date of that send.

**Form Submitted** - Along with showing the name and time and date of the Form submission, expanding the details on this event type shows the data collected on the Form and the location of the Form - called the referrer.

**Imported** - Dates, times, and file names for all CSV imports that included a Contact.

**Integration Sync Notice** - Information about connections with Integrations.

**Message Queue** - When exceeding a Contact's frequency limits for a Channel and a message on that Channel later triggers to send, a Message Queue event displays with the Channel and the ID for the message that's queued. Expanding details displays:

* originally scheduled send date
* rescheduled send date
* current status

If the message is ``Pending``, clicking the X button cancels it.

**Page Hit** - Time and date of page visits, and the URL if it's a tracked page on your site or the internal name of a Mautic Landing Page. You may view more information, if tracked, by expanding the details of this event type.

**Point Gained** The ID number of either:

* The global point action (in the **Points** section of Mautic)

* The Campaign where the point action exists, along with the name of the global point action or the Campaign, the number of Points added or subtracted, and the time & date of the point change

**Segment Membership Change** - When adding or removing Contacts from Segments by any method, those changes display in the event history.

**Stage Changed** - If you are using **Stages** in Mautic, changes to those Stages displays in the event history

**Text Message Received** - This event type is for SMS replies, if you are using SMS and have SMS reply tracking configured. Outbound SMS display as ``Campaign Event Scheduled`` or ``Campaign Action Triggered``.

**UTM Tags Recorded** - If you're using UTM tags and record them from a Form submission, Landing Page hit, etc., Mautic displays them here. Expanding the details displays the recorded tags.

**Video View Event** - Details in this event type include the length of time a prospect watched the video, the percentage of the video watched, the page where the video displays - known as Referrer - and the URL of the video file.

Some Plugins contain specific events. The events display and are searchable after installing and configuring the Plugin.

Exporting the change log
------------------------

You can export the Contact's change log to CSV for offline analysis or record-keeping. The CSV includes columns for each event's timestamp, action, details, and the User or source that triggered the change.

To export the change log:

.. vale off

#. Click the down arrow icon to open dropdown menu in the upper right corner of the Contact detail page.
#. Select the export option.

.. vale on

.. image:: images/contact_change_log_export_menu.png
    :align: center
    :alt: Contact detail view with the Options dropdown open, showing the Export item

|

.. _notes:

Notes
=====

You can use Mautic as a basic Customer Relationship Management - CRM - system. You or your teammates can write Notes for a specific Contact. Mark a Note with a specific purpose, such as General, Email, Call, or Meeting. You can also define a date for a meeting or a call.

Note permissions
----------------

Mautic has dedicated permissions for Notes, separate from Contact permissions. This allows administrators to control who can create, view, edit, and delete Notes independently of Contact access.

The edit and delete buttons for Notes appear based on your Notes permissions and Note ownership:

* **Edit own** - You can edit Notes you created, regardless of which User owns the Contact.
* **Edit others** - You can edit Notes created by other Users.
* **Delete own** - You can delete Notes you created.
* **Delete others** - You can delete Notes created by other Users.

For example, if you have ``Edit own`` Notes permission, you can edit your own Notes on any Contact you can view - even Contacts owned by other Users. However, you can't edit Notes that other Users created unless you also have ``Edit others`` permission.

See :doc:`/users_roles/managing_roles` for details on configuring permissions.

Social
======

If a Contact record includes social profiles, you can see them in the **Social** tab. You must have the respective profiles set up in **Settings** > **Plugins**.

Integrations
============

If the Contact exists in other tools has connections through Plugin or API Integrations, you'll see those here. This helps identify where a Contact came from, or what other internal systems the Contact exists in.

Map
===

If Mautic knows the coordinates of the Contact from a geolocation IP lookup service, it displays a fourth tab with a map so you can easily see the Contact's location. If Mautic knows more locations for this Contact as they travel, you'll see all the locations there. If Mautic doesn't know any location, the tab won't show up.

.. vale off

Change Contact Segments
=======================

.. vale on

.. image:: images/change-segments.jpeg
    :align: center
    :alt: Screenshot of change Segment

|

1. Click the **drop down box arrow** in the top right hand corner of the Contact detail. 

2. Select **Segments**. A modal box shows up where you'll see all the Segments. The green switch means that the Contact belongs to the Segment, the orange switch means the opposite. 

3. Click the **switch** to add/remove the Contact to/from the Segment.

.. vale off

Change Contact Campaigns
========================

.. vale on

1. Click the **drop down box arrow** in the top right hand corner of the Contact detail. 

2. Select **Campaigns**. A modal box shows up where you'll see all the Campaigns. The green switch means that the Contact belongs to the Campaign, the orange switch means the opposite. 

3. Click the **switch** to add/remove the Contact to/from the Campaign.

.. vale off

Merge two Contacts
==================

.. vale on

If you have two Contacts in the Mautic database who are physically one person, you can merge them with the Merge feature.

#. Click on the Contact you want to keep. This Contact remains after merging.
#. On the Contact detail, click the dropdown arrow in the top right-hand corner.
#. Select the **Merge** option.

   |

   .. image:: images/contact_merge_option.png
      :align: center
      :alt: Merge option highlighted in the Contact actions drop-down menu on the Contact detail.

   |

#. Once the pop-up window appears, type to search for the Contact you want to merge, then open the dropdown menu to select it. Mautic deletes this duplicate Contact after merging.
#. Click the **Merge** button.

   |

   .. image:: images/merge_contacts.png
      :align: center
      :alt: Merge Contact pop-up window with a search field, a Choose the Contact to merge with select box, and the Merge button.

   |

When you merge Contacts, the main Contact receives the following data:

.. vale off

* **Field data** - Values from the merged Contact fill empty fields on the main Contact.
* **Owner** - If the main Contact doesn't have an owner, it inherits the merged Contact's owner.
* **Stage** - If the main Contact doesn't have a Stage, it inherits the merged Contact's Stage. If both Contacts have a Stage, the main Contact keeps its own.
* **Points** - Points from both Contacts combine.
* **Tags** - Tags from both Contacts combine.
* **Company associations** - Company associations from the merged Contact transfer to the main Contact. If both Contacts have a primary Company, the main Contact keeps its primary. If only the merged Contact has a primary Company, the main Contact inherits that primary designation.
* **Audit log** - Audit log entries from the merged Contact transfer to the main Contact. The main Contact's **Audit log** tab shows the history of both Contacts.
* **Do Not Contact** - Do Not Contact records from the merged Contact transfer to the main Contact. If both Contacts have a record for the same Channel, the main Contact keeps only one. A record where the Contact unsubscribed takes priority over a record with another reason, such as a bounce or a manual change. Among records with the same priority, Mautic keeps the most recent one. If both records have the same date and time, the main Contact keeps its own.

.. vale on

.. vale off

Send Email to Contact
=====================

.. vale on

This option lets Users send an individual Email, either manually created with the builder or from a template Email. The **From Name** and **From Email Address** default to the User sending the message.

.. vale off

Enter a **Subject** when you send the Email. If you leave it empty, Mautic displays the error 'A subject is required.'

.. vale on

.. _Contact tracking:

Contact tracking
****************

The act of monitoring the traffic and activity of Contacts can sometimes be somewhat technical and frustrating to understand. Mautic makes this monitoring simple and easy to configure.

Website monitoring
==================

It's possible to use Mautic to monitor all traffic on a website by loading a JavaScript file - recommended - or by adding a tracking pixel to resources. It's important to note that traffic isn't monitored from logged-in Mautic Users. To verify that the JavaScript/pixel is working, use an incognito or private browsing window or log out of Mautic prior to testing.

Note that by default, Mautic won't track traffic originating from the same :xref:`private network` as itself, but you can configure Mautic to track this internal traffic by setting the ``track_private_ip_ranges`` configuration option to ``true`` in ``app/config/local.php`` and clearing the :xref:`symfony cache`.

.. vale off

Tracking script (``JavaScript``)
--------------------------------

.. vale on

Since Mautic 1.4 the JavaScript tracking method is the primary way of website tracking. To implement it: 

1. Go to Mautic > *Settings* by clicking the cogwheel at the top right > *Configuration* > *Tracking Settings* to find the JS tracking code build for the Mautic instance

2. Insert the code before the ending ``<body/>`` tag of the website you want to track

Or, copy the code below and change the URL to your Mautic instance.

Mautic sets cookies with a lifetime of 1 year, with returning visitors identified exclusively by the cookie. If no cookie exists yet, Mautic creates a new Contact and sets the cookie.

Make sure you enter your website URL correctly as outlined in the :doc:`CORS settings</configuration/settings>`.

Note that if a browser doesn't accept cookies, this may result in each hit creating a new visitor.

.. code-block:: javascript

  <script>
      (function(w,d,t,u,n,a,m){w['MauticTrackingObject']=n;
          w[n]=w[n]||function(){(w[n].q=w[n].q||[]).push(arguments)},a=d.createElement(t),
          m=d.getElementsByTagName(t)[0];a.async=1;a.src=u;m.parentNode.insertBefore(a,m)
      })(window,document,'script','http(s)://example.com/mtc.js','mt');

      mt('send', 'pageview');
  </script>

*Don't forget to change the scheme (http(s)) either to http or https depending what scheme you use for your Mautic. Also, change [example.com] to the domain where your Mautic runs.*

The advantage of JavaScript tracking is that the tracking request - which can take quite long time to load - loads asynchronously, so it doesn't slow down the tracked website. JavaScript also allows you to track more information automatically:

* **Page Title** is the text written between ``</title>`` tags

* **Page Language** is the language defined in the browser.

* **Page Referrer** is the URL which the Contact came from to the current website.

* **Page URL** the URL of the current website.

``mt() events``
~~~~~~~~~~~~~~~

mt() supports two callbacks, ``onload`` and ``onerror`` accepted as the fourth argument. The ``onload`` method fires at loading of the pixel. If the pixel fails for whatever reason, it triggers ``onerror``.

.. code:: shell

     mt('send', 'pageview', {}, {
        onload: function() {
            redirect();
        },
        onerror: function() {
            redirect();
        }
    });

Local Contact cookie (first party cookie)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
.. _local-contact-cookies:

If you've configured CORS to allow access from the domain where you've embedded the mtc.js, Mautic places a cookie on the same domain with the name of ``mtc_id``. This cookie has the value of the ID for the currently tracked Contact but isn't used to track the Contact. This enables the server side software to access the Contact ID, and thus providing the ability to integrate with Mautic's REST API as well.

Valid Domains for CORS must include the full domain name as well as the protocol. For example, ``http://example.com``, if you serve up secure and non-secure pages you should include both ``https://example.com`` as well ``http://example.com``. All subdomains will need to be listed as well for example, ``http://example.com`` and ``http://www.example.com`` , if your server allows this. If you would like to allow all subdomains, an asterisk can be used as a wildcard for example, ``http://*.example.com``.

Tracking of custom parameters
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

You can attach custom parameters or overwrite the automatically generated parameters to the ``pageview`` action as you could to the tracking pixel query. To do that, update the last row of the preceding JS code like this:

``mt('send', 'pageview', {email: 'my@email.com', firstname: 'John'});``

This code sends all the automatic data to Mautic and adds also ``email`` and ``firstname``. Your system must generate the values of those fields.

The tracking code also supports Company fields. Mautic can assign a Company to your tracked Contact based on Company name. Then you have to add the ``**company**`` or ``**companyname**`` parameter to the tracking code, along with other Companies fields such as ``companyemail``, ``companyaddress1``, ``companyaddress2``, ``companyphone``, ``companycity``, ``companystate``, ``companyzipcode``, ``companycountry``, ``companywebsite``, ``companynumber_of_employees``, ``companyfax``, ``companyannual_revenue``, ``companyindustry``, ``companyindustry``, ``companydescription``.

You can also use Contact tags and UTM codes.

``mt('send', 'pageview', {email: 'my@example.com', firstname: 'John', company: 'Mautic', companyemail: 'mautic@example.com', companydescription: 'description of company', companywebsite: 'https://example.com', tags: 'addThisTag,-removeThisTag', utm_campaign: 'Some Campaign'});``

.. vale off

Load Event
~~~~~~~~~~

.. vale on

To have JS call a function on loading of a request, define an ﻿``onload`` function in the options. This is possible due to the asynchronous loading of the JS tracking request. Here's how you do it:

``mt('send', 'pageview', {email: 'my@example.com', firstname: 'John'}, {onload: function() { alert("Tracking request is loaded"); }});``

Tracking pixel
==============

It's recommended to use the tracking script with CORS properly configured instead of the tracking pixel. If that's not possible for whatever reason, use the tracking pixel. The tracking pixel uses third party cookies for tracking.

``https://example.com/mtracking.gif``

Tracking pixel query
--------------------

To get the most out of the tracking pixel, it's recommended that you pass information of the web request through the image URL.

Page information
~~~~~~~~~~~~~~~~

Mautic currently supports ``page_url``, ``referrer``, ``language``, and ``page_title`` - note the deprecation of ``url`` and ``title`` due to conflicts with Contact fields.

UTM code
~~~~~~~~

Currently, Mautic uses ``utm_medium``, ``utm_source``, ``utm_campaign``, ``utm_content``, and ``utm_term`` to generate the content in a new timeline entry.

``utm_campaign`` is the timeline entry's title.

``utm_medium`` displays using the following Font Awesome classes:

All the UTM tags are available in the time entry, just by toggling the entry details button.

Please note that Mautic records UTM tags only on a Form submission that contains the action "Record UTM Tags".

.. list-table:: 
   :widths: 100 100
   :header-rows: 1

   * - Values
     - Class
   * - social, ``socialmedia``
     - ``fa-share-alt`` if utm_source isn't available, otherwise Mautic uses ``utm_source`` as the class. For example, if ``utm_source`` is Twitter, the entry uses ``fa-twitter``.
   * - ``email``, ``newsletter``
     - ``fa-envelope-o``
   * - ``banner``, ``ad``
     - ``fa-bullseye``
   * - ``cpc``
     - ``fa-money``
   * - ``location``
     - ``fa-map-marker``
   * - ``device``
     - ``fa-tablet`` if ``utm_source`` isn't available otherwise Mautic uses ``utm_source`` as the class. For example, if ``utm_source`` is ``Mobile``, Mautic uses ``fa-mobile``.
  
All the UTM tags are available in the time entry, just by toggling the entry details button.

Please note that Mautic records UTM tags only on a Form submission that contains the action "Record UTM Tags".

Updating Contact fields
~~~~~~~~~~~~~~~~~~~~~~~

You can also pass information specific to your Contact by setting Mautic Contact ``field(s)`` to be publicly editable. Note that values appended to the tracking pixel should be ``url`` encoded - %20 for spaces, %40 for @, etc.

.. _Tags in manage Contacts:

Tags
~~~~

You can change the Contact's Tags by using the ``tags`` query parameter. You can separate multiple Tags by comma. To remove a Tag, prefix it with a dash (minus sign).

For example, ``mtracking.gif?tags=ProductA``,-ProductB would add the ProductA Tag to the Contact and remove ProductB.

Embedding the pixel
-------------------

If you're using a Content Management System, the easiest way is to let one of the available Plugins do this for you - see below. Note that the Plugins may not support all Contact fields, UTM codes or Contact tags.

Here are a couple code snippets that may help as well:

HTML snippet
~~~~~~~~~~~~

.. code-block:: shell

    <img src="https://example.com/mtracking.gif?page_url=http%3a%2f%2fexample.com%2fyour-product-page&page_title=Some%20Cool%20Product&email=user%40theirdomain.com&tags=ProductA,-ProductB" style="display: none;"  alt="mautic is open source marketing automation" />

PHP snippet
~~~~~~~~~~~

.. code-block:: php

    $d = urlencode(base64_encode(serialize(array(
    'page_url'   => 'https://' . $_SERVER[HTTP_HOST] . $_SERVER['REQUEST_URI'],
    'page_title' => $pageTitle,    // Use your website's means of retrieving the title or manually insert it
    'email' => $loggedInUsersEmail // Use your website's means of user management to retrieve the email
    ))));

    echo '<img src="https://example.com/mtracking.gif?d=' . $d . '" style="display: none;" />';

JavaScript snippet
~~~~~~~~~~~~~~~~~~

.. code-block:: javascript

    <script>
        var mauticUrl = 'https://example.com';
        var src = mauticUrl + '/mtracking.gif?page_url=' + encodeURIComponent(window.location.href) + '&page_title=' + encodeURIComponent(document.title);
        var img = document.createElement('img');
        img.style.width  = '1px';
        img.style.height  = '1px';
        img.style.display = 'none';
        img.src = src;
        var body = document.getElementsByTagName('body')[0];
        body.appendChild(img);
    </script>

.. vale off

Available Plugins
~~~~~~~~~~~~~~~~~

.. vale on

Mautic makes this even easier by providing key Integrations to many existing Content Management Systems. You can download and use any of the following Plugins to automatically add that tracking pixel to your website.

.. vale off

* Joomla! 
* Drupal
* WordPress
* TYPO3
* Concrete5
* Grav

.. vale on

These are just a few of the Integrations already created by the Mautic community. It's expected that the list grows as developers submit their own Integrations.

.. note:: 

    It's important to note that you aren't limited by these Plugins and you can place the tracking pixel directly on any HTML page for website tracking.

Identify visitors by tracking URL
---------------------------------

There's a configuration section for identifying visitors by tracking URL although this isn't recommended for use as it's open to abuse with spoof tracking. If enabled, Mautic identifies returning visitors by tracking URLs from Channels - especially from Emails - when no cookie exists yet.

.. note:: 

    For this to work you must mark the Email Contact field as a unique identifier and it must be publicly editable in your Mautic configuration.

How are Contacts tracked with the tracking script?
==================================================

When using the tracking script, Mautic tracks Contacts with third party cookies on the Mautic instance's domain and/or the browser's local storage.

Although the script writes first party cookies to the tracked domain which expires with the session, they're **not** used for tracking. See :ref:`Local Contact cookie (first party cookie)<local-contact-cookies>`.

When a Contact visits the website for the first time, the tracking script makes a call to Mautic. Mautic looks for the ``mautic_device_id`` cookie on its domain. If Mautic finds the cookie and identifies the ``device_id`` in its database, it associates the request with the Contact tied to that specific device.

Mautic returns the Contact ID, the device ID, and a legacy session ID which is the same as the device ID. Mautic stores these values in the browser's local storage - if applicable - and it's written to the site's domain as a first party cookie - not used for tracking.```

The next time the tracking script sends a request to Mautic, it uses the device ID from the browser's local storage to identify the tracked Contact. If Mautic can't find it, it uses the cookies stored on it's own domain, using third party cookies to identify the Contact.

Contacts who turn off tracking
------------------------------

.. vale off

A Contact can turn off tracking in the :doc:`Preference Center</contacts/preference_center>` by selecting **No** for **Record when I open your emails**. When they save that choice, Mautic stops recognizing their browser:

.. vale on

* Mautic expires the ``mautic_device_id``, ``mtc_id``, and ``mautic_referer_id`` cookies on its own domain right away.
* Mautic removes the tracking ID from each of the Contact's devices, so a device ID that the browser keeps in local storage or in an old cookie no longer identifies the Contact.

The copies of ``mtc_id`` and ``mautic_device_id`` that the tracking script stored on your website's domain, as cookies and in local storage, stay in the browser. The device ID in them no longer identifies the Contact. Mautic tracks later visits from that browser as a new anonymous visitor, with a new Contact and new tracking cookies. If that visitor identifies themselves later, for example by submitting a Form with their email address, Mautic merges the anonymous Contact into the Contact who turned off tracking. The merged Contact keeps the page visits and other activity that Mautic recorded for the anonymous visitor after the Contact turned off tracking.

While tracking is off, Mautic doesn't give the Contact's devices a tracking ID or write tracking cookies for the Contact. The tracking script gets no Contact ID or device ID back, including when it loads Dynamic Content for the Contact. Mautic doesn't identify the Contact from their IP address, even with **Identify visitors by IP** set to **Yes** in the :ref:`tracking settings <Mautic tracking settings>`.

Turning off tracking doesn't stop Mautic from recording activity that comes from a tracked link in an Email. The link still identifies the Contact, so Mautic records the link click, the Landing Page visit, and any Asset download from it on the Contact's profile. The click or visit still triggers the Tags, Points, Campaign decisions, and Webhooks set up for it. Mautic doesn't write tracking cookies for the Contact in this case either, so if your website loads the tracking script, Mautic tracks the browser as a new anonymous visitor.

When the Contact downloads an Asset while tracking is off, the download adds to the Asset's **Total downloads** but not to its **Unique downloads**. Mautic has no tracking ID to tell whether the browser downloaded the Asset before.

If the Contact selects **Yes** again later, Mautic tracks them with new identifiers. It doesn't restore the old ones.

When you merge two Contacts and the merged Contact has tracking turned off, Mautic removes the tracking IDs from all its devices. This includes the devices it takes over from the other Contact.

Mobile monitoring
=================

The essence of monitoring what happens in an App is similar to monitoring what happens on a website. Mautic contains the building blocks needed for native - or pseudo-native - and HTML5-wrapper based Apps, regardless of platform.

In short, use named screen views - for example, ``main_screen`` - in your App as your page_url field in the tracker, and the Contact's Email as the unique identifier, see next section for detailed instructions.

Steps in Mautic
---------------

1. Make the Email field publicly editable, this means that a call to the tracking GIF with the variable ``email`` gets properly recognized by Mautic.

2. Set up a Form, as the access point of your Campaign - for example, a new Contact Email. Make this Form as simple as you can, as you POST to it from your App. The typical Form URL you POST to is ``https://example.com/form/submit?formId=<form_id>``

You can get the ID from the Mautic URL as you view / edit the Form in the Mautic interface or in the Forms tables, last column. You can find the Form Fields by looking at the HTML of the 'Manual Copy' of the HTML in the Forms editing page.

3. Define in your Campaigns the screens you want to use as triggers - for example, ``cart_screen`` etc. Mautic isn't looking for a real URL in the Form ``https://`` for ``page_url``, any typical string would do. Like this: ``https://example.com/mtracking.gif?page_url=cart_screen&email=myemail@example.com``

.. vale off

In your App
-----------

.. vale on

A best-in-class approach is to have a class (say 'Mautic') that handles all your tracking needs. For example, this sample method call would POST to the Form with ID 3 - see previous section.

 .. note:: 
  
  For conciseness and ubiquity, these samples are in JavaScript / ECMAScript-type language, use similar call in your mobile App language of choice.

``mautic.addContact("myemail@example.com",3)``

And then, to track individual Contact activity in the App, this sample call would make an ``HTTP`` request to the tracker:

``mautic.track("cart_screen", "myemail@example.com")``

Which is nothing more than an ``HTTP`` request to this GET-formatted URL - as also shown in previous section:

``https://example.com/mtracking.gif?page_url=cart_screen&email=myemail@example.com``


.. important:: 

    Make sure in your App, that the ``HTTP`` request is using a cookie - if possible, re-use the cookie from the ``mautic.addcontact`` POST request prior - **and** that you reuse this cookie from one request to the next. This is how Mautic - and other tracking software - knows that it's really the same Contact. If you can't do this, you may run into the - unlikely but possible - case where you have multiple Contacts from the same IP address and Mautic merges them all into a single Contact, as it can't tell who is who without a cookie.

.. vale off

Google Analytics and Facebook Pixel tracking support
====================================================

.. vale on

Mautic supports Contact tracking using Google Analytics and the Facebook pixel. Go to Mautic **Configuration** > **Tracking Settings** and set up:

* **Google Analytics ID**
* **Facebook Pixel ID**

Tracking codes support also Google Analytics USERID and Facebook Pixel Advanced Matching.

.. vale off

Campaign action Send tracking event
-----------------------------------

.. vale on

There is a Campaign action which allows you to send a custom event to Google Analytics or Facebook Pixel - it depends on there being a 'Visits a Page' decision immediately before it in the Campaign workflow.

.. vale off

How to test Google Analytics tracking code and campaign action
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. vale on

* Install **Tag Assistant** and enable recording on your website
* Create Campaign with the 'Visits a Page' decision and 'Send tracking event' action
* Test it and verify in the Tag Assistant debug window that you see one ``Pageview`` request and one event

.. image:: images/google-analytics-tag-assistent.png
    :align: center
    :alt: Screenshot of Google Analytics

|

.. vale off

How to test Facebook Pixel tracking code and Campaign action
------------------------------------------------------------

.. vale on

* Install the Facebook Pixel Helper
* Create Campaign with a 'Visits a Page' decision and a 'Send tracking event' action
* Test it and verify in the Facebook Pixel Helper debug window that you see one ``Pageview`` and one custom event action

.. image:: images/facebook-pixel-helper.png
    :align: center
    :alt: Screenshot of Facebook pixel

|

You can use events for Remarketing with Analytics and Facebook Ads.

.. vale off

Other Online Monitoring
=======================

.. vale on

There are several other ways to monitor Contact activity and attach Points to those activities. Website monitoring is only one way to track Contacts. Other Contact monitoring activities can consist of forum posts, chat room messages, mailing list discussion posts, GitHub/Bitbucket messages, code submissions, social media posts, and a myriad of other options.

Troubleshooting
===============

If the tracking doesn't work, take a look at the :ref:`troubleshooting<troubleshooting>` section.

Cookies used by Mautic
======================

This is a list of cookies potentially used by Mautic when tracking Contacts. Note that if using the tracking script, Mautic uses the browser's local storage to store a device ID used to track the Contact.

Third party cookies
-------------------

.. list-table:: Campaign Actions in Mautic
    :header-rows: 1
    :widths: 20 25 30 25

   * - Name
     - Expiration
     - Used by Mautic for tracking?
     - Description
   * - mautic_device_id	
     - 1 year	
     - Yes	
     - Used by Mautic to track the Contact for either the tracking pixel or if the same key isn't found in the browser's local storage for the monitored site.
   * - ``mtc_id``	
     - session	
     - No	
     - Stores the Mautic ID of the tracked Contact. No longer used - deprecated in Mautic 2.13 - but retained for backwards compatibility.
   * - ``mautic_referer_id``	
     - session	
     - Yes	
     - Stores a reference to the last tracked page for the Contact and used by Mautic to determine when a Contact exists a page they visited.
   * - ``mtc_sid``
     - session	
     - No	
     - Deprecated cookie that's the same as ``mautic_device_id``. It's no longer actively used by Mautic but kept for BC reads.
   * - ``mautic_session_id`` 
     - unknown	
     - No	
     - Deprecated in Mautic 2 - no longer supported - and removed from Mautic 3

First party 
-----------

.. list-table:: Campaign Actions in Mautic
    :header-rows: 1
    :widths: 20 25 30 25

   * - Name
     - Expiration
     - Used by Mautic for tracking?
     - Description
   * - mautic_device_id	
     - session	
     - No	
     - The monitored site may use this, but isn't used by Mautic to actively track the Contact.
   * - ``mtc_id``	
     - session	
     - No	
     - Stores the Mautic ID for the tracked Contact. It's not used for tracking. The monitored site can use this to leverage Mautic's REST API on the backend for the purposes of manipulating the Contact.
   * - ``mtc_sid``
     - session	
     - No	
     - Deprecated cookie that's the same as ``mautic_device_id``. It's no longer used by Mautic but kept for BC reads.