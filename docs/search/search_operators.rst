.. vale off

Searching Mautic
################

.. vale on

Search operators and filters
****************************

Mautic offers a variety of search operators and filters for drilling down into relevant resources. To filter a list view, type a search filter in the search box, or use the filter dropdown and the **Quick filters** button next to it. The following sections describe the available search filters and operators.

.. image:: images/contacts-list-search-filters.png
   :align: center
   :alt: Contacts list toolbar with the filter dropdown, search box, and Quick filters button highlighted
   :width: 600

|

Mautic also has a 'global search' feature. In the top left-hand corner, click the magnifying glass icon next to the Mautic logo/notifications icon. This opens a search input where you can search across multiple different entities.

.. image:: images/global-search.png
   :align: center
   :alt: Mautic global search

|

Filter dropdown on list views
=============================

Most list views, including Contacts, Emails, Companies, and Segments, show a dropdown to the left of the filter input. Use it to scope a search to a single field without knowing the underlying query syntax.

.. image:: images/contacts-filter-scope-dropdown.png
   :align: center
   :alt: Filter scope dropdown on the Contacts list view
   :width: 600

|

'Standard' is the default option and keeps the usual free-text search behavior. To search within one field, pick it from the dropdown and type your term in the filter box. Mautic combines the two into the matching search filter. For example, selecting 'First Name' on Contacts and typing ``John`` runs the ``firstname:John`` search.

The available options differ by entity. On Contacts, you can scope to fields such as 'First Name', 'Last Name', 'Email', 'Company', 'Segment', 'Tag', 'Owner', and 'Country', and any Custom Fields you've created appear together under a Custom Fields heading. On Emails, you can scope to fields such as 'Subject', 'Name', 'Language', and 'Category'. Some options, such as ``is:mine`` or ``is:published``, apply on their own the moment you select them, without a typed term.

Choosing a field only changes which field your next term searches. It doesn't change how the search runs. The scoped search still appears in full in the URL, for example ``?search=subject:foo``, so you can bookmark or share a filtered view.

On the Contacts list, the dropdown also reminds you that you can type a filter directly. Start typing in the filter box to see query suggestions. For example, type ``zip`` to find the ``zipcode:`` filter. This helps when the field you want isn't in the dropdown.

.. image:: images/contacts-filter-scope-hint.png
   :align: center
   :alt: Filter dropdown hint prompting you to type a query in the filter box
   :width: 600

|

The fields you select in the dropdown map to the same search filters and operators described in the following sections, so you can always type them directly instead.

Filter list views by Category
=============================

Use the Category filter to show only the items that belong to one or more Categories. The filter is available on the list views for Assets, Campaigns, Dynamic Content, Emails, Focus Items, Forms, Landing Pages, Point Actions, Point Triggers, Segments, Stages, and Webhooks.

To filter a list by Category:

#. Open the list view, for example **Segments**.
#. Next to the search box, click the **Quick filters** button.

   |

   .. image:: images/segments-quick-filters-button.png
      :align: center
      :alt: Quick filters button next to the search box on the Segments list view
      :width: 600

   |

#. Under **More**, select one or more Categories in the Category filter.
#. Click **Apply selected**.

   |

   .. image:: images/segments-quick-filters-category.png
      :align: center
      :alt: Quick filters popover with two Categories selected under More and the Apply selected button
      :width: 600

   |

The list then shows only the items assigned to any of the selected Categories. On the Emails list, the same filter also offers Segments and Themes, and on the Campaigns list it also offers Contact sources.

Mautic adds a ``category:{category alias}`` search filter to the search box for each Category you select. You can combine the Category filter with the status and ownership quick filters, a typed search, sorting, and pagination. To clear the Category filter, click the **Quick filters** button and click **Reset**. Reset keeps any text in the search box, so clear that text too to show the full list.

.. vale off

Filter Segments and Emails by type
==================================

.. vale on

Use the type quick filters to show only one kind of Segment or Email, for example to review the Segments you maintain by hand or the Emails that Campaigns and Forms send.

To filter a list by type:

#. Open the **Segments** or **Emails** list view.
#. Next to the search box, click the **Quick filters** button.
#. Select a type:

   .. vale off

   * On the Segments list, under **Segment type**, select **Dynamic segment** or **Static segment**.
   * On the Emails list, under **Type**, select **Segment emails** or **Triggered emails**.

   .. vale on

#. Click **Apply selected**.

   .. vale off

   |

   .. image:: images/segments-quick-filters-type.png
      :align: center
      :alt: Quick filters popover on the Segments list with Dynamic segment selected under Segment type and the Apply selected button highlighted
      :width: 600

   |

   .. image:: images/emails-quick-filters-type.png
      :align: center
      :alt: Quick filters popover on the Emails list with Segment emails selected under Type and the Apply selected button highlighted
      :width: 600

   |

   .. vale on

Each type adds a search filter to the search box, so you can also type it directly:

* ``is:dynamic`` shows Segments that have filters, so Mautic adds and removes Contacts automatically.
* ``is:static`` shows Segments without filters, where Contacts only change when you add or remove them manually.
* ``is:segment`` shows Segment Emails.
* ``is:triggered`` shows Triggered Emails.

Filter Webhooks by event type
=============================

Filter the Webhooks list by event type to find the Webhooks that send a specific kind of activity, such as Email opens or Form submissions.

To filter Webhooks by event type:

#. Click the settings wheel in the top right corner and select **Webhooks**.

   |

   .. image:: images/webhooks-quick-filters-button.png
      :align: center
      :alt: Settings menu open from the settings wheel in the top right corner, with the settings wheel and the Webhooks item highlighted
      :width: 300

   |

#. Next to the search box, click the **Quick filters** button. The popover that opens includes the **Event type** group.
#. Under **Event type**, select an event type.
#. Click **Apply selected**.

   |

   .. image:: images/webhooks-quick-filters-event-type.png
      :align: center
      :alt: Quick filters popover on the Webhooks list with the Email event type selected and the Apply selected button highlighted
      :width: 600

   |

The list then shows only the Webhooks subscribed to at least one event of that type. Each event type covers these options from the **Webhook Events** list that you choose from when you create or edit a Webhook:

.. vale off

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Event type
     - Webhook Events
   * - **Company**
     - * Company Create/Update Event
       * Company Deleted Event
       * Contact Company Subscription Change Event
   * - **Contact**
     - * Contact Identified Event
       * Contact Updated Event
       * Contact Points Changed Event
       * Contact Deleted Event
       * Contact Channel Subscription Change Event
       * Contact Segment Membership Change Event
   * - **Email**
     - * Email Send Event
       * Email Open Event
   * - **Form**
     - Form Submit Event
   * - **Page**
     - Page Hit Event
   * - **Text message**
     - Text Send Event

.. vale on

Each event type adds an ``event:`` search filter to the search box, such as ``event:email``. If you select more than one event type, the list shows only the Webhooks subscribed to all of them. To show Webhooks subscribed to any of several event types, type the event types separated by commas, for example ``event:email,form``. To exclude Webhooks subscribed to an event type, add an exclamation mark, for example ``!event:email``.

Search operators
================

Here are some search operators you can use:

* ``+`` plus sign - Search for the exact string, for example, if you search for ``+admin``, then ``administrator`` won't match.

* ``!`` exclamation mark - Not equals string
  
* ``" "`` double quotes - Search by phrase
  
* ``( )`` parentheses - Group expressions together.
  
* ``OR`` - By default the expressions joins as ``AND`` statements. Use the OR operator to change that.

* ``%`` - Use the % as a wildcard to search for specific names or values in a phrase for example, to find all Companies with the word ‘Technologies’ then type %technologies%
  
Search operators filters
========================

Here are some search filters you can use:

Contacts search filters
-----------------------

.. code-block::
    
    is:anonymous
    is:unowned
    is:unsegmented (Contacts that aren't in any Segment)
    is:mine
    email:*
    segment:{segment_alias}
    segment_source:manually_added (use with segment:{segment_alias})
    segment_source:filter_added (use with segment:{segment_alias})
    segment_source:manually_removed (use with segment:{segment_alias})
    name:*
    company:*
    owner:*
    ip:*
    ids:ID1,ID2 (comma separated IDs, no spaces)
    common:{segment_alias} + {segment_alias} + ...
    tag:*
    stage:*
    stage_id:STAGE_ID (Contacts in the Stage with this ID)
    form:{form_alias} (Contacts who submitted the Form with this alias)
    email_sent:EMAIL_ID
    email_read:EMAIL_ID
    email_queued:EMAIL_ID
    email_pending:EMAIL_ID

.. note::

   The ``segment_source`` filter finds Contacts by how they joined or left a Segment, so it only works together with a ``segment`` filter. For example, ``segment:newsletter segment_source:manually_added`` returns the Contacts added to the ``newsletter`` Segment manually, and ``segment:newsletter segment_source:filter_added`` returns the ones that Mautic added because they match the Segment's filters. ``segment:newsletter segment_source:manually_removed`` returns the Contacts removed from the Segment manually. They aren't Segment members, so ``segment:newsletter`` alone doesn't return them. Without a ``segment`` filter, ``segment_source`` returns no Contacts.

Custom Fields search filters
----------------------------

.. code-block::

    is:indexed
    is:unique
    is:systemdefault
    is:usercreated

Companies search filters
------------------------

.. code-block:: 

    ids:ID1,ID2 (comma separated IDs, no spaces)
    is:published
    is:unpublished
    is:mine
    is:unowned
    is:uncategorized
    category:{category alias}

Campaigns search filters
------------------------

.. code-block::

    ids:ID1,ID2 (comma separated IDs, no spaces)
    is:published
    is:unpublished
    is:expired
    is:pending
    is:mine
    is:uncategorized
    category:{category alias}
    source:segment
    source:form

Segments search filters
-----------------------

.. code-block:: 

    ids:ID1,ID2 (comma separated IDs, no spaces)
    is:global
    is:dynamic
    is:static
    is:preference
    name:*
    category:category-alias

Assets search filters
---------------------

.. code-block:: 

    ids:ID1,ID2 (comma separated IDs, no spaces)
    is:mine
    is:published
    is:unpublished
    name:*
    is:uncategorized
    category:{category alias}
    is:image
    is:video
    is:audio
    is:document

The file type filters match an Asset's MIME type. Mautic ignores MIME type parameters, so an Asset with the MIME type ``text/plain; charset=utf-8`` matches ``is:document``. If an Asset has no MIME type, or has the generic ``application/octet-stream`` type, Mautic matches its file extension instead. Start a file type filter with ``!``, for example ``!is:image``, to exclude that type.

* ``is:image`` - MIME types that start with ``image/``, and Photoshop files. Extensions: ``jpg``, ``jpeg``, ``png``, ``gif``, ``webp``, ``svg``, ``bmp``, ``tif``, ``tiff``, ``psd``, and ``ico``.
* ``is:video`` - MIME types that start with ``video/``. Extensions: ``mp4``, ``webm``, ``ogv``, ``mov``, ``wmv``, ``avi``, ``mkv``, and ``mpeg``.
* ``is:audio`` - MIME types that start with ``audio/``. Extensions: ``mp3``, ``wav``, ``ogg``, ``oga``, ``m4a``, ``aac``, and ``flac``.
* ``is:document`` - PDF, rich text, plain text, and CSV files, Microsoft Word, Excel, and PowerPoint files, including macro-enabled files, and OpenDocument text, spreadsheet, and presentation files. Extensions: ``pdf``, ``doc``, ``docx``, ``docm``, ``xls``, ``xlsx``, ``xlsm``, ``ppt``, ``pptx``, ``pptm``, ``odt``, ``ods``, ``odp``, ``rtf``, ``txt``, and ``csv``.

Other file types, such as ZIP files, don't match any file type filter.

Forms search filters
--------------------

.. code-block:: 
   
    ids:ID1,ID2 (comma separated IDs, no spaces)
    is:mine
    is:published
    is:unpublished
    is:expired
    is:pending
    has:results
    has:actions
    name:*
    is:uncategorized
    category:{category alias}

The Form status and content filters match these Forms:

.. vale off

* ``is:expired`` - active Forms whose **Deactivate at (date/time)** has passed.
* ``is:pending`` - active Forms whose **Activate at (date/time)** is still in the future.
* ``has:results`` - Forms with at least one submission.
* ``has:actions`` - Forms with at least one Form action, such as sending an Email or adding the Contact to a Segment.

.. vale off

Landing Pages search filters
----------------------------

.. vale on

.. code-block:: 

    ids:ID1,ID2 (comma separated IDs, no spaces)
    is:published
    is:unpublished
    is:mine
    is:uncategorized
    is:prefcenter
    category:{category alias}
    lang:{lang code}

.. vale off

Dynamic Content search filters
------------------------------

.. vale on

.. code-block:: 

    ids:ID1,ID2 (comma separated IDs, no spaces)
    is:published
    is:unpublished
    is:mine
    is:uncategorized
    is:prefcenter
    category:{category alias}
    lang:{lang code}

Emails search filters
---------------------

.. code-block:: 

    ids:ID1,ID2 (comma separated IDs, no spaces)
    is:published
    is:unpublished
    is:mine
    is:uncategorized
    is:segment
    is:triggered
    category:{category alias}
    lang:{lang code}

Focus Items search filters
--------------------------

.. code-block:: 

    ids:ID1,ID2 (comma separated IDs, no spaces)
    is:published
    is:unpublished
    is:mine
    is:uncategorized
    category:{category alias}
    style:bar
    style:modal
    style:notification
    style:fullpage

.. vale off

Use the ``style:`` filters to show only the Focus Items that use a given :ref:`style <Focus Items styles>`. You can also open **Quick filters** on the Focus Items list, select **Bar**, **Modal**, **Notification**, or **Full Page** under **Style**, and click **Apply selected** to add the matching filter to the search box. You can select only one style at a time.

.. vale on

Manage actions search filters
-----------------------------

.. code-block:: 

    ids:ID1,ID2 (comma separated IDs, no spaces)
    is:published
    is:unpublished
    is:mine
    is:uncategorized
    category:{category alias}
    type:gain (actions that add Points)
    type:loss (actions that deduct Points)
    is:repeatable

Manage triggers search filters
------------------------------

.. code-block:: 

    ids:ID1,ID2 (comma separated IDs, no spaces)
    is:published
    is:unpublished
    is:mine
    is:uncategorized
    category:{category alias}

Stages search filters
---------------------

.. code-block:: 

    ids:ID1,ID2 (comma separated IDs, no spaces)
    is:published
    is:unpublished
    is:mine
    is:uncategorized
    category:{category alias}

Reports search filters
----------------------

.. code-block:: 

    ids:ID1,ID2 (comma separated IDs, no spaces)
    is:published
    is:unpublished
    is:mine
    is:scheduled
    source:{data source}

Users search filters
--------------------

.. code-block:: 

    ids:ID1,ID2 (comma separated IDs, no spaces)
    is:admin
    is:active
    is:inactive
    is:never_logged_in
    email:*
    name:*
    position:*
    role:*
    username:*
    Roles
    ids:ID1,ID2 (comma separated IDs, no spaces)
    is:admin
    name:*

Webhooks search filters
-----------------------


.. code-block:: 

    ids:ID1,ID2 (comma separated IDs, no spaces)
    is:published
    is:unpublished
    is:mine
    is:uncategorized
    name:*
    category:{category alias}
    event:company
    event:lead (or event:contact)
    event:email
    event:form
    event:page
    event:text-message