Assets
######

Assets are pieces of content you want to make available for your Contacts to access. You want to track and analyse  who is viewing or downloading your Assets. You also may want to personalize the Contact's journey based on what Assets they interacted with. You may also do scoring based on interaction with Assets.

.. vale off

Managing Assets
***************

Asset Categories
================

.. vale on

Mautic allows you to organize Assets into Categories, which helps you easily locate resources. To create a new Category, review the :doc:`/categories/categories-overview` documentation.

.. vale off

Working with Assets
===================

.. vale on

Before creating an Asset, first establish and publish any Categories required. It's not possible to assign Assets to unpublished Categories. If you wish to use an Integration such as the Amazon S3 Plugin to host your files, set this up before creating an Asset.

.. vale off

Creating a new Asset
====================

.. vale on

Navigate to Components > Assets. Mautic lists any Assets you have previously created. Click New to begin creating an Asset.

You create Assets by uploading local resources on your computer, or by locating the Asset from a remote storage host such as Amazon S3. There are limitations by size due to the settings of your server - any such restriction may display as a warning message in the file upload section.

.. vale off

Add UTM codes to Asset
~~~~~~~~~~~~~~~~~~~~~~

.. vale on

UTM parameters appended to the download link means that UTM data is available in the resource download Report.

.. code-block:: php

  /asset/{id}:{name}?utm_source=test&utm_medium=test&utm_campaign=test&utm_id=test&utm_term=test&utm_content=test


.. vale off

Uploading an Asset
~~~~~~~~~~~~~~~~~~

.. vale on

To upload an Asset, either drag the file into the box, or click in the box to open a file upload window. On selection of the file, it's automatically uploaded and appears in the boxed area. Depending on the type of file uploaded, a preview may display after the upload completes.

|

.. image:: images/assets/asset_create.png
  :width: 600
  :alt: New Asset screen with the file upload box, the Title and Description fields, and the Category, Projects, Language, Track downloads, availability, and search engine indexing options

|

The following fields are available:

.. vale off

* **Title** - the title for the Asset
* **Description** - an internally used description to inform other Mautic Users what the Asset is and/or where it's used.
* **Category** - used to organize resources - see :doc:`/categories/categories-overview` for more information
* **Projects** - the Projects that this Asset belongs to. You can select more than one. To select Projects, you need the **Associate with other entities** Project permission. See :doc:`/projects/projects-overview` for more information.
* **Language** - the language of this Asset - can be helpful in multilingual marketing Campaigns and for reporting purposes
* **Track downloads** - whether Mautic links downloads of this Asset to the Contacts who download them. A new Asset that you create in Mautic starts with the value of **Track asset downloads** in the :ref:`Mautic tracking settings`, and then keeps its own value. Changing the global setting later doesn't change existing Assets, and an Asset set to **Yes** tracks downloads even when the global setting is **No**. Set this to **No** for an Asset whose downloads you never want linked to Contacts, such as a public brochure. Mautic still serves the file but doesn't record the download on a Contact. Even with **Yes**, the :ref:`automatic tracking filtering` applies, so Mautic never links downloads from visitors who send Do Not Track or Global Privacy Control signals. When you upgrade, existing Assets start with the value of **Track asset downloads**, so they start at **No** if you had turned the global setting off. Campaign and Marketplace exports don't include this setting, so an imported Asset starts from the global setting of the Mautic instance you import it into.
* **Available for use** - whether the Asset is available. Set it to **Yes** to make the Asset available within the scheduled dates, or **No** to make it unavailable.
* **Available from (date/time)** - the date and time at which the Asset becomes available
* **Unavailable from (date/time)** - the date and time at which the Asset stops being available
* **Block search engines from indexing this file** - Set this to **Yes** to keep search engines from indexing files such as ``PDF`` or ``DOCX`` files. Mautic then sends the ``X-Robots-Tag: noindex, nofollow, noarchive`` HTTP header with the file. This works only for files you upload to Mautic. For a remote Asset, Mautic redirects the download to the remote URL and doesn't send the header. If set to **No**, Mautic doesn't send the header, and search engines could index your files.

.. vale on

By default Mautic allows the following file types:

.. code-block:: text

  csv, doc, docx, epub, gif, jpg, jpeg, mpg, mpeg, mp3, odt, odp, ods, pdf, png, ppt, pptx, tif, tiff, txt, xls, xlsx, wav

If you need to add extra file types, configure the maximum size of upload or the Assets directory, navigate to **Configuration > Asset Settings**.

|

.. image:: images/assets/asset_settings.png
  :width: 600
  :alt: Asset Settings tab in Configuration, with fields for the Asset directory path, maximum upload size, and allowed file extensions

|

.. vale off

Using remote Assets
~~~~~~~~~~~~~~~~~~~

.. vale on

Instead of uploading a file from your computer, you can either provide a link to a file on a cloud storage provider or browse your integrated cloud storage provider - for example, an Amazon S3 bucket - by selecting the Remote tab, rather than Local.

**Optional remote URL validation:**

You can enable optional remote URL validation by adding ``'validate_remote_domains' => true`` to the ``config/local.php`` file.

When you enable this validation, Mautic only allows domains listed in **Configuration > System Settings > Miscellaneous Settings > Allowed remote domains**. The validation also considers the domain of your Mautic instance valid.

.. vale off

Viewing an Asset
================

.. vale on

Once you've uploaded an Asset, you'll want to make it available for your Contacts to access it. Using the Download URL from the Asset section in Mautic, you can track which Contacts are downloading or viewing the Assets.

.. vale off

To count an Asset's downloads without linking them to Contacts, set the Asset's **Track downloads** option to **No**.

.. vale on

Copy and paste the link into your website, on a Landing Page, or as a link in an Email. 

.. note:: 
    In a Mautic Email or Landing Page, append ``?stream=1`` to the end of the URL to open the Asset in a new tab.

Whether the Asset downloads or opens in a new tab depends on the Contact's browser settings. To gate an Asset by requiring them to submit some information before downloading, you may have a Form submit action to download an Asset.

To ensure that Contacts are providing you with valid Email addresses for high-value Assets, attach the Asset to an Email and use the send Email Form submit action rather than instantly downloading the Asset.

Asset download counts
~~~~~~~~~~~~~~~~~~~~~

When you view an Asset, Mautic shows **Total downloads**, which counts every download, and **Unique downloads**, which counts the first download from each browser or device that Mautic tracks. A Contact who downloads the Asset on two devices adds two unique downloads. The Assets list shows the total in the **Download count** column. Mautic doesn't count a download a User makes while logged in to Mautic, so testing your own Asset links doesn't change the counts.

Mautic counts only downloads that succeed. A request doesn't count when Mautic can't serve the file, for example because the Asset isn't available for use or its file is missing. A failed request also doesn't stop the Contact's next successful download from counting as unique. For a remote Asset, Mautic counts the download when it redirects the visitor to the remote URL, so the download still counts if the remote server then fails to serve the file.

.. vale off

Mautic counts downloads from visitors who send a Do Not Track or Global Privacy Control signal, even though it doesn't track those visitors. These downloads only add to **Total downloads**, because Mautic can't tell whether the visitor downloaded the Asset before. Mautic serves the file as usual, but to respect the visitor's privacy it doesn't:

* Record the download on a Contact or show it in the **Downloads** chart
* Store an IP address or set tracking cookies such as ``mtc_id`` and ``mautic_device_id``
* Trigger the **Downloads asset** Campaign decision or the **Downloads an asset** Point Action

The same applies when an Asset's **Track downloads** option is **No**. Mautic counts each download of that Asset in **Total downloads** only, and doesn't link it to a Contact.

Mautic doesn't count downloads from bots, from IP addresses excluded from tracking, or from ``HTTP HEAD``, prefetch, and prerender requests, because these requests don't come from a person downloading the file. For details, see :ref:`Automatic tracking filtering<automatic tracking filtering>`.

.. vale on

When Mautic sends an Asset as an Email attachment, it adds one to both **Total downloads** and **Unique downloads** for each recipient as it sends the Email, before the recipient opens the file. Each send counts as unique, even when the same Contact received the Asset before.

Download counts are aggregate analytics. If you set **Record aggregate analytics** to **No** in the :ref:`Mautic tracking settings`, downloads no longer change **Total downloads**, **Unique downloads**, or the **Download count** column. This applies to downloads from the Asset's link and to Email attachments. Mautic still records each tracked Contact's downloads in their activity history.

.. vale off

Editing an Asset
================

.. vale on

You can edit an Asset by clicking on the 'edit' button while viewing the Asset, or by selecting the arrow next to the checkbox for the Asset, and selecting 'edit'. The edit screens are the same as the view screens,with the saved content already populated in the fields.

.. vale off

Filtering Assets by file type
=============================

.. vale on

To find Assets of one kind, such as all images, filter the Assets list by file type.

#. Go to **Components > Assets**.
#. Open **Quick filters**. The **Type** group contains **Image**, **Video**, **Document**, and **Audio**.
#. Select a type, then click **Apply selected**. Mautic adds its search filter to the search box and lists only Assets of that type.

You can filter by one type at a time. Applying another type replaces the first one.

You can also type the ``is:image``, ``is:video``, ``is:document``, or ``is:audio`` search filter directly. Combine it with other search filters, such as ``is:published``, to narrow the list further. An Asset must match every search filter you type, so typing two file type filters, such as ``is:image is:video``, returns no Assets. For the file types each filter matches, see :ref:`Assets search filters <Assets search filters>`.

.. vale off

Downloading multiple Assets
===========================

.. vale on

To get copies of several Asset files at once, for example to back them up or reuse them elsewhere, download them from the Assets list as a single ZIP file.

.. vale Mautic.FeatureList = NO

#. Go to **Components > Assets**.
#. Select the checkbox next to each Asset you want to download.
#. In the selection bar at the top of the table, click the three-dot icon.
#. Click **Download selected assets**.

.. image:: images/assets/assets_download_selected.png
  :width: 800
  :alt: Three selected Assets in the Assets list, with red boxes highlighting the selected checkboxes, the three-dot icon in the selection bar, and the Download selected assets option.

.. vale Mautic.FeatureList = YES

Your browser downloads a ZIP file named ``assets-batch-{date}-{time}.zip``. Each file in the ZIP file keeps its original filename. If two selected Assets share a filename, Mautic adds a number to the later one, such as ``brochure (1).pdf``.

A batch download has these limits:

* You can select up to 100 Assets at a time.
* The combined size of the selected files can't exceed 500 MB.
* You can include only Assets that you uploaded to Mautic. Mautic can't add remote Assets, such as files on Amazon S3, to the ZIP file.
* You need permission to view each selected Asset.

If any selected Asset breaks one of these limits, or its file isn't available, Mautic shows an error message and doesn't download any files. Clear the Assets that cause the problem from your selection and try again.

.. vale off

Deleting an Asset
=================

.. vale on

It's possible to delete an Asset by clicking on the **Delete** button while viewing the Asset, or by selecting the arrow next to the checkbox for the Asset, and selecting **Delete**. Mautic displays a confirmation screen, prompting confirmation that you wish to delete the Asset.

.. warning::

   Once you delete an Asset, you can't retrieve it, and Mautic no longer shows the download statistics for that Asset. Contacts keep any Points they earned by accessing the Asset. If Mautic stores the Asset's file locally, deleting the Asset also permanently deletes that file. If the Asset references a remote file - for example a URL or a cloud storage provider such as Amazon S3 - Mautic removes only the Asset record and doesn't delete the remote file. Where possible, set **Available for use** to **No** for Assets that you no longer use instead of deleting them.

Display Assets directly in the browser
======================================

By default, Mautic supports the following file types for direct display in the browser:

.. vale off

- gif
- jpg
- jpeg
- mpg
- mpeg
- mp3
- pdf
- png
- wav

.. vale on

If you want to change this default behavior, you can modify the ``local.php`` file and set an array of extensions for the ``streamed_extensions`` parameter.
