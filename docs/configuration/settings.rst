Mautic configuration settings
#############################

Proper configuration is important for branding, performance, and the User experience for your team as they do their jobs. 
These settings mostly don't need changing after initial configuration.

To open the settings, go to **Settings** > **Configuration**. Each section in the left navigation, such as **System Settings** or **Email Settings**, opens on its own screen. Saving updates only the settings in the current section, so save your changes before you open another section:

* **Save** saves the section and keeps it open.
* **Save & Close** saves the section and returns you to the Dashboard.
* **Cancel** discards your changes and returns you to the Dashboard.

If you select a link in Mautic before you save, such as another section or a menu item, Mautic asks you to confirm that you want to discard your changes. Select **Confirm** to leave without saving, or **Cancel** to stay. If you close or reload the browser tab instead, your browser shows its own prompt to confirm that you want to leave.

Choosing a file to upload, such as the **Identity provider metadata file** in **User/Authentication Settings**, doesn't count as an unsaved change. Mautic uploads the file only when you save the section. If the file is your only change and you leave the section without saving, neither Mautic nor your browser asks you to confirm, and Mautic doesn't upload the file.

If a setting in the section isn't valid, Mautic shows an alert at the top of the screen and expands the panel that contains the field to correct.

System settings
***************

General settings
================

.. image:: images/general-settings.png
  :width: 600
  :alt: Screenshot showing General Settings Configuration in Mautic

.. _site-url:

* **Site URL** - This is where Mautic is physically installed. Set the URL for this site here. Cron jobs needs this to correctly determine absolute URLs when generating links for Emails, etc. It 's also called Mautic's 'base URL'.

* **Mautic's root URL** - When a User signs in to their Mautic instance, they go to ``mautic.example.com``. However, that Landing Page is also accessible to the public. If a Contact visits that address, they see the Mautic login page for that instance.

  To brand that Landing Page, create a Mautic Landing Page that you'd want to greet any Contacts who visit your root ``URL``. Once you've done that, Users can sign in into Mautic by visiting ``mautic.example.com/s/login``.

* **404 page** - Select the Landing Page that you want to use as the 404 Landing Page. If you don't want to use Mautic's default 404 error page, create a custom Landing Page and select that Landing Page here. If you don't select any page, Mautic uses the default error page.


* **Path to the cache, log, and images directory** - These are the file system paths where Mautic saves the cache, logs, and images.

System defaults
===============

.. image:: images/system-default-settings.png
  :width: 600
  :alt: Screenshot showing System defaults Settings Configuration in Mautic

.. vale off

* **Default item limit per page** - The number of Contacts, Campaigns, Emails, Assets, and other items which display on each page when you go to an item section. The default is ``10``.

* **Default timezone** - The User's default time zone, typically set to the time zone of the Company headquarters. Mautic allows the User to set their own time zones via their profile. The default is ``UTC``.

  For example: headquarters is in Boston and Mautic's timezone is ``America/New York``. A User in San Francisco which is Pacific Time may set ``America/Los Angeles`` to use Pacific Time in the User interface.

* **Default language** - The initial language assigned to Users. Individual Users may select their own settings. Mautic uses ``English - United States`` by default.

* **Cached data timeout (minutes)** - Mautic caches data to speed up page loads. Update this setting to change how long Mautic caches the data for. Mautic uses ``10 minutes`` as the default.

* **Date Range Filter Default** - Sets the default for how far back from the current date Mautic looks for data in Reports including Campaign and Email snapshots charts on the item page. This setting allows you to control the default for how far back from the current date Mautic looks for data. If you've changed the setting on a Report, Mautic uses what you've entered. Mautic's default value is ``1 Month``.
   
* **Default format for full dates, date only, short dates, and time only** - The default setting uses the standard American time format. The letters in the boxes are PHP code. See the :xref:`PHP manual for date functions`.

.. vale on

CORS settings
=============

Cross-Origin Resource Sharing - CORS - allows data to pass between your website and Mautic.

.. image:: images/cors-settings.png
  :width: 600
  :alt: Screenshot showing CORS Settings Configuration in Mautic

* **Restrict Domains** - When set to No, any website can pass information to Mautic. Selecting ``Yes`` to limit communication with your Mautic instance to websites listed in Valid Domains is **strongly recommended**.

* **Valid Domains** - A list of domains allowed to communicate with your Mautic instance. In the text box, list the exact URL of the top level domain you want to allow, one per line. For example: ``http://www.example.com`` tracks any activity on the non-secure example.com website, but ``https://www.example.com`` won't because this is only tracking on a secure ``https://`` website. Mautic also uses this list to decide which websites a Form submission can return the Contact to. For more information, see :ref:`Adding Forms to Pages`.

* **Trusted hosts** - Explicitly allow hosts that can send requests to Mautic. Enter the domain name where you installed Mautic, such as ``mautic.example.com``. Separate multiple hosts with a comma. You can also use regular expressions for advanced matching, which Mautic encloses with ``/`` delimiters. For instance, ``.*\.?example.com$`` becomes ``/.*\.?example.com$/``. If left empty, Mautic responds to all hosts.

  Mautic validates your input during the save process. Invalid domain names or regular expression patterns trigger an error message.

  .. caution::

     Incorrect settings can prevent access to your Mautic instance. Getting locked out requires manually editing the database or configuration file to fix the setting.

* **Trusted proxies** - To configure the IP addresses that Mautic should trust as proxies. This setting is mandatory when using Mautic behind an SSL terminating proxy. Separate multiple IP addresses by a comma. i.e ``127.0.0.1, 10.0.0.0/8, fc00::/7``

.. note::

  In the Valid Domains field, don't include a slash at the end. For example, use ``https://www.example.com`` instead of ``https://www.example.com/``.

Miscellaneous settings
======================

.. image:: images/miscellaneous-settings.png
  :width: 600
  :alt: Screenshot showing Miscellaneous Settings Configuration in Mautic

* **IP lookup service** - By default, Mautic uses :xref:`MaxMind's` database to identify the city of a website visitor, based on the location of the Internet Service Provider - ISP - for their IP address.

* **IP lookup service authentication** - To use any IP lookup service which requires authentication, enter your credentials.
  
* **List of IPs not to track Contacts with** - To turn off tracking for particular IP addresses, enter the addresses, one per line. Mautic doesn't recommend adding your office IP address. If you list your internal IP address, Mautic won't track clicks, page hits, etc., from that IP, **including when you are testing** which can cause difficulties.

* **List of known Bots** - Mautic has the feature to identify and turn-off tracking for several known bots. To track activity from those bots, remove them from this list. To turn off tracking for other bots, add them here - one per line.

  .. note::

     .. vale off

     In addition to this configurable list, Mautic automatically detects common bots using the Matomo device-detector library. This includes well-known bots like Googlebot, Bingbot, and social media crawlers, which improves the accuracy of your Email open and page visit statistics without any additional setup.

     .. vale on
  
* **URL Shortener** - If you use a URL shortening service like bit.ly for links in SMS messages, enter your access token here.

.. note:: 

    For bit.ly, use the following URL structure: ``https://api-ssl.bitly.com/v3/shorten?access_token=[ACCESS_TOKEN]&format=txt&longUrl``

* **Item max lock time** - When a User edits a Campaign, Email, Landing Page, etc., Mautic locks the item to prevent simultaneous edits by other Users. When the initial User saves and closes or cancels out, the item may remain locked for this period of time. The default is ``0 seconds``.

* **Translate page titles** - To translate page titles in the Contact activity history from non-Latin characters to Latin - English - characters.


Update settings
===============

.. image:: images/update-settings.png
  :width: 600
  :alt: Screenshot showing Update Settings Configuration in Mautic

* **Set the minimum stability level required for updates** - This allows you to receive notifications for early access releases. Always read the release notes before updating to an early access release. Set the minimum stability level required for updates. 

* **Update Mautic through Composer [beta]**  - Set to 'Yes' if you update Mautic through Composer. This is a prerequisite if you want to install and update Plugins through the Marketplace. This becomes the default installation and update method in Mautic 5.

Theme settings
**************

.. image:: images/theme-settings.png
  :width: 600
  :alt: Screenshot showing Theme Settings Configuration in Mautic

* **Default Theme** - Applies a Theme to any Form which doesn't have a Theme already applied. If you don't have a Landing Page for your Preference Center, but have preference settings turned on in Email settings, Mautic creates a default Preference Center page using the Form styling from the Theme selected here.

API settings
************

.. image:: images/api-settings.png
  :width: 600
  :alt: Screenshot showing API Settings Configuration in Mautic

Complete API documentation is available on the :xref:`Mautic REST API` section in the Developer Documentation.

* **API enabled** - Select Yes to pass data in and out of Mautic through the API.

* **Enable http basic auth?** - Enables basic authentication for Mautic's API. It's recommended to only use this with secure sites (https).

* **Access token lifetime** - When authorizing a new app or Integration, this setting limits how long the access token is valid - in minutes. The default is ``60`` minutes.

  For example - You add a new Integration to your SaaS platform. Enter 30 here to limit the access token validity to ``30`` minutes. If you haven't completed the authentication in that period of time, you must revalidate.

* **Refresh token lifetime** - When using OAuth 2.0, the lifetime of the refresh token used to request a new access token once expired. Once the refresh token expires, you must reauthorize. The default is ``14`` days.

Asset settings
**************

.. image:: images/assets-settings.png
  :width: 600
  :alt: Screenshot showing Assets Settings Configuration in Mautic

* **Path to the Asset directory** - Set the absolute path to the Assets upload folder. In order to prevent the public from accessing Assets, use a directory outside of the public web root.

* **Maximum size Megabytes** - Set the maximum size of uploaded Assets in Megabytes.

* **Allowed file extensions** - Extensions of files separated by commas. You can only upload files with the specified file extensions.

Campaign settings
*****************

.. image:: images/campaign-settings.png
  :width: 600
  :alt: Screenshot showing Campaign Settings Configuration in Mautic

* **Wait time before retrying a failed action** - If for any reason a Campaign action doesn't execute, this is the length of time Mautic waits before trying again.

* **Use date range for all views** - When viewing a Campaign, the date range of actions, conditions, decisions, and Contacts displayed in the tabs, Mautic uses this date range by default.

* **Use summary statistics** - Improves performance when viewing a Campaign with thousands of events per day by using summarized data. When you first turn on this setting you need to run a :ref:`Cron job<Campaign Cron jobs>` to summarize existing data.

* **Campaign Reactivation Behaviour** - Configure how Mautic handles scheduled events with relative delays in the middle of the workflow when you reactivate a Campaign after a period of deactivation. This setting provides a global default that you can override for an individual Campaign. This setting affects how the :ref:`Campaign Cron jobs<Campaign Cron jobs>` schedule events. See the :ref:`Campaign reactivation behavior` section for more information.

  Available options:

  * **Count delay regardless of activation state** - Mautic keeps the originally calculated event date. Events execute based on the calendar days in the original schedule, regardless of whether the Campaign was active or inactive during those days. This is the default behavior.

  * **Restart on reactivation** - The delay counter resets when you reactivate the Campaign. Mautic reschedules events to execute the full delay period starting from the last activation date.

  * **Count delay only while active** - Events only count days when the Campaign remains active. If you deactivate the Campaign, those days don't count toward the delay. Mautic reschedules events accordingly when you reactivate the Campaign.

Optimal for Contact event scheduler
===================================

.. image:: images/optimal-event-scheduler-settings.png
  :width: 600
  :alt: Screenshot showing Optimal for Contact event scheduler settings configuration in Mautic

The optimal for Contact event scheduler settings allow you to configure the default timing and caching options used in the optimized event scheduler for Campaigns.

* **Default Optimal Start Hour** - Set the default start hour for the optimal interaction window when specific Contact data is unavailable.
* **Default Optimal End Hour** - Set the default end hour for the optimal interaction window when specific Contact data is unavailable.
* **Default Optimal Days** - Select the default days of the week considered optimal for interaction when specific Contact data is unavailable.
* **Interaction Data Cache Timeout** - Choose how long to cache the interaction data for.
* **Fetch Interactions From** - Select the time frame for fetching interaction data. This determines how far back to look for interactions.
* **Interaction Fetch Limit** - Set the maximum number of interactions of each type - for example: Page hits, Email reads, Form submits - to retrieve for timing optimization.

.. vale off

Advanced Campaign performance settings
======================================

.. vale on

Mautic provides additional performance-related configuration parameters for Campaigns that you must configure by editing the ``config/local.php`` file directly. These settings help you balance UI responsiveness against database load on high-volume instances.

* ``campaign_event_cache_ttl`` - Controls how long Mautic caches Campaign event statistics - such as execution counts shown in the Campaign builder - before refreshing them from the database. The default is ``600`` seconds, which is 10 minutes. Lower values provide fresher statistics in the UI but increase the number of database queries. Higher values reduce database load but delay the appearance of new executions in the UI. Set to ``0`` to turn off caching entirely.

  To configure this setting, you can add or modify the parameter in your ``config/local.php`` file:

  .. code-block:: php

     'campaign_event_cache_ttl' => 600, // seconds

  .. note::

     To use this setting, you must enable Doctrine result caching in your Mautic instance.

* ``campaign_contact_count_cache_ttl`` - Controls how long Mautic caches Campaign Contact counts before refreshing them from the database. The default is ``43200`` seconds, which is 12 hours. Adjust this value if you need Campaign Contact counts to update more frequently.

  .. code-block:: php

     'campaign_contact_count_cache_ttl' => 43200, // seconds

Email settings
**************

Email transport settings
========================

As Mautic uses the :xref:`Symfony Mailer` library since v5, it supports all Symfony Mailer core Plugins out of the box. 

SMTP transport
--------------

The SMTP transport is the default transport used for sending Emails with Mautic. It's configured in the Mautic configuration under the Email Settings tab. The configuration is the same as in the :xref:`Symfony Mailer` documentation.

Mautic now uses a specific way of providing the connection details for Email transports to interpret, known as a Data Source Name, or DSN. This is the example Data Source Name configuration mentioned in the :xref:`Symfony Mailer` documentation for SMTP:

.. code-block:: shell

    smtp://user:pass@smtp.example.com:port

Mautic creates this automatically from the values entered in the Email configuration:

.. image:: images/smtp-dsn.png
    :width: 400
    :alt: SMTP API DSN example

.. list-table:: Example DSN ``smtp://user:pass@smtp.example.com:port/path?option1=value1&option2=value2`` explained
    :widths: 10 20 150
    :header-rows: 1
    :stub-columns: 1

    * - DSN part
      - Example
      - Explanation
    * - Scheme
      - ``smtp``
      - Defines which transport Plugin handles the Email sending. It also defines which other DSN parts must be present.
    * - User
      - ``john``
      - Some transport wants username and password to authenticate the connection. Some public or private key. Some just API key.
    * - Password
      - ``pa$$word``
      - As mentioned previously, read the documentation for your particular transport and fill in the fields it requires. For SMTP enter the password in this field.
    * - Host
      - ``smtp.mydomain.com``
      - For SMTP, this is the domain name where your SMTP server is running. Other transports may have the domain handled within the Plugin, so they may instruct you to enter ``default`` here.
    * - Path
      - ``example/path``
      - This is usually empty. For SMTP this may be the path to the SMTP server. For other transports this may be the path to the API endpoint. Enter according to the documentation for your transport.
    * - Port
      - ``465``
      - Important for SMTP. The port value defines the encryption used. This is usually ``465`` for SSL or ``587`` for TLS. Avoid using port 25 for security reasons. For other transports this may be the port to the API endpoint.
    * - Options
      - ``timeout=10``
      - This is optional. This may be the timeout for the connection or similar configuration. The configuration allows you to create multiple options.

.. note::
  Use Mautic's global configuration to paste in the DSN information, especially the API keys and passwords. The values must be URL-encoded, and the configuration form does that for you. If you are pasting DSN settings directly into the ``config/local.php`` file, you must URL-encode the values yourself.


.. vale off

Example API transport installation
----------------------------------

.. vale on

.. warning::
  Installing Symfony Transports is possible when you've :doc:`installed Mautic via Composer </getting_started/how_to_install_mautic>`.

If you want to use :xref:`SendGrid` API instead of SMTP to send Emails, for example, you can install the official Symfony SendGrid Transport by running the following command mentioned alongside others in the :xref:`Symfony Mailer` documentation.

.. code-block:: shell

    composer require symfony/sendgrid-mailer

After that, you can configure the transport in the Mautic configuration. The example DSN is again mentioned in the :xref:`Symfony Mailer` documentation along with other transports. In the example of using the SendGrid API, the DSN looks like this:

.. code-block:: shell

    sendgrid+api://KEY@default

This is how you would configure Mautic's Email configuration:

  .. image:: images/sendgrid-api-dsn.png
    :width: 400
    :alt: SendGrid API DSN example

To replace the SendGrid API key, add it to the relevant field in the Email configuration and save. Mautic now uses the SendGrid API to send Emails.

.. warning::
  It's a nice perk that Mautic can use any transport provided by Symfony Mailer. However, be aware that such transports from Symfony **don't support batch sending, even via API**. They only send one Email per request, as opposed to a thousand Emails per request as is the case with some Mautic transports, which can make them slow at scale. They also **don't support transport callback handling used for bounce management**. If you plan to send larger volumes of Emails or need to use features which require callback handling, please consider using Email transports built specifically for such use. These Plugins are available in the :doc:`Mautic Marketplace </marketplace/marketplace>`.

The table below lists available transport Plugins created for Mautic to include support for batch sending and callback handling.

.. vale off

.. list-table:: 
   :widths: 40 60
   :header-rows: 1

   * - Link to Packagist
     - Command for installing
   * - :xref:`sparkpost-transport`
     - ``composer require ts-navghane/sparkpost-plugin``
.. vale on

Configuring the Queue
=====================

The system can either send Emails immediately or queue them for processing in batches by a :doc:`Cron job </configuration/cron_jobs>`. Documentation relating to configuring the queue is in the :doc:`queue </queue/queue>` section.

Immediate delivery
------------------

This is the default means of delivery. As soon as an action in Mautic triggers an Email to send, it's sent immediately. If you expect to send a large number of Emails, you should use the queue. Sending Email immediately may slow the response time of Mautic if using a remote mail service, since Mautic has to establish a connection with that service before sending the mail. Also attempting to send large batches of Emails at once may hit your server's resource limits or Email sending limits if on a shared host.

Queued delivery
---------------

Mautic works most effectively with high send volumes if you use the queued delivery method. Mautic stores the Email in the configured spool directory until the execution of the command to process the queue. Set up a :doc:`Cron job </configuration/cron_jobs>` at the desired interval to run the command:

.. code-block:: shell
    
    php /path/to/mautic/bin/console messenger:consume email

Some hosts may have limits on the number of Emails sent during a specified time frame and/or limit the execution time of a script. If that's the case for you, or if you just want to moderate batch processing, you can configure batch numbers and time limits in Mautic's Configuration. See the :doc:`Cron job documentation </configuration/cron_jobs>` for more specifics.


Mail send settings
==================

.. image:: images/mail-send-settings.png
  :width: 600
  :alt: Screenshot showing Mail Send Settings Configuration in Mautic

* **Name to send mail as** - The default name Emails come from. This is typically something like ``{YourCompany Marketing Team}`` or ``{YourCompany}``. You can also use Contact field tokens such as ``{contactfield=companyname|Default Name}`` to personalize the sender name per Contact.

* **Email address to send mail from** - The Email address for the name you're sending mail from. The address displays in the ``From:`` field when your Contacts receive your Emails. You can use Contact field tokens like ``{contactfield=companyemail|info@default.com}`` to send from Contact-specific Email addresses, such as the Contact's assigned Company Email. When using tokens, always provide a default value after the ``|`` character as a fallback.

.. note::

  Ensure that you configure your sender domain, ``DKIM``, bounce, and click tracking domains. For more information, see the :ref:`Email<emails>` documentation.

* **Reply to address** -  To have Contacts reply to a different address than the specified From address, add the desired address here. This is the default ``reply-to`` address where messages are sent from Mautic unless it is overridden in an individual Email. If this field is blank, Mautic uses the address specified in **Email address to send mail from**. The ``reply-to`` setting is useful if your configured sender domain - which you use in the from address - contains a subdomain that doesn't have MX records or is otherwise an address that can't receive Emails.
  
* **Custom return path (bounce) address** - Set a custom return path/bounce Email address for Emails sent from the system. Note that some mail transports, such as GMail, won't support this.

* **Email address length limit** - This setting determines the maximum allowed length for Email addresses, including the display name. The default value is 320 characters. If an Email address - including the display name - exceeds this limit, Mautic uses only the Email address without the display name when sending Emails. This helps prevent errors with Email servers that have strict length restrictions. You can adjust this value if you need to accommodate longer Email addresses or if you want to set a more restrictive limit.

* **Mailer is owner** - If Contacts in Mautic have owners, select Yes to use the Contact owner as the sender of Emails to any Contacts they're listed as the owner for.

  .. note::

     When enabled, **Mailer is owner** sends Emails from the Contact's owner, overriding system defaults and plain Email From addresses. However, tokenized From addresses on an Email's **Advanced** tab take precedence over the owner sender when the token resolves to a valid value. Every Contact owner's domain must have ``SPF`` and ``DKIM`` records. You can configure this setting for individual Emails, rather than globally. For more information, see :ref:`mailer as owner` and :ref:`sender resolution hierarchy`.

* **Service to send mail through** - Select the Email service provider you use, and enter your credentials.

For information on configuring S/MIME Email signing to verify Email authenticity, see :doc:`/configuration/smime_email_signing`.

See :ref:`here<contact's unsubscribe email preferences>` to set the Contact's Email subscription preferences.
  
Default frequency rule
======================

.. vale off

* **Do Not Contact more than <number> each <period>** - This limits the number of Emails a Contact receives in a certain period of time: day, week, or month. You can adjust this at the individual Contact level, either manually or via the **Preference Center** setting. Emails with **Send to unsubscribed contacts** enabled don't count towards this limit. You configure **Send to unsubscribed contacts** directly within each Email's settings, not in the **Preference Center**.

.. vale on

.. image:: images/default-frequency-rule.png
   :width: 600
   :alt: Screenshot showing Default Frequency Rule Configuration in Mautic

.. note::

   .. vale off

   More information is available in the :doc:`Default Frequency Rule documentation </contacts/frequency_rules>`.

   .. vale on

Monitored inbox settings
========================

.. image:: images/monitored-inbox-settings.png
  :width: 600
  :alt: Screenshot showing Monitored Settings Configuration in Mautic

* **Default Mailbox** - If your messages are going to bounce, this inbox is where you receive those bounce notifications.

* **Bounces** - A folder to monitor for new bounce messages or Emails.

* **Unsubscribe Requests** - A folder to monitor for new unsubscribe requests. 

* **Contact Replies** - Similar to the monitored inbox for bounces, this is the inbox Mautic checks for Contact replies. Using :ref:`Replies to Email<email settings>` decisions in any Campaign requires configuration. With ``Use custom connection settings?`` set to ``no``, Mautic checks the default mailbox. If set to ``yes``, you may track a different mailbox for replies.

Message settings
================

.. image:: images/message-settings.png
  :width: 600
  :alt: Screenshot showing Message Settings Configuration in Mautic

* **Text for the** ``{webview_text``} **token** - The message indicating the reader can view the Email in their browser. The default is; ``Having trouble reading this Email? Click here``.
  
  To change the text, change the message between the ``<a href="|URL|">`` and ``</a>`` tags. Don't change the ``|URL|`` text, because that's a token, which creates a unique URL for each Contact.

* **Default Email signature** - The signature for your default Emails, which pairs with the name & Email address in the **Mail Send** settings.

* **Append tracking pixel into Email body?** - To track Email opens, select **Yes**. Select **No** to prevent tracking, reporting on, and using decisions based on Email opens.

* **Collect email scanner diagnostics** - Select **Yes** to record anonymous data about the requests that reach your Emails, so you can study link scanner behavior. Mautic also adds a hidden link to HTML Emails. This setting doesn't change how Mautic tracks opens and clicks. See :ref:`How to collect link scanner diagnostics<how to collect link scanner diagnostics>`.

* **Convert embed images to Base64** - Select **Yes** to display embedded images in Emails using embedded base64 code rather than as embedded images.

* **Disable trackable URLs** - Removes tracking from URLs in your Emails. Select Yes to prevent tracking, reporting on, and using decisions based on link clicks. Some Email service providers don't like redirecting URLs. Using trackable URLs in your Emails may impact deliverability.

* **Default UTM source** - Sets a site-wide default ``utm_source`` value that pre-populates the UTM source field when creating a new Email. Existing Emails and cloned Emails retain their own values. Leave blank to use no default.

* **Default UTM medium** - Sets a site-wide default ``utm_medium`` value that pre-populates the UTM medium field when creating a new Email. Existing Emails and cloned Emails retain their own values. Leave blank to use no default.

* **Default UTM Campaign** - Sets a site-wide default ``utm_campaign`` value that pre-populates the UTM Campaign field when creating a new Email. Existing Emails and cloned Emails retain their own values. Leave blank to use no default.

* **Default UTM content** - Sets a site-wide default ``utm_content`` value that pre-populates the UTM content field when creating a new Email. Existing Emails and cloned Emails retain their own values. Leave blank to use no default.

.. note::

  The default UTMs only apply when creating a **new** Email. Editing an existing Email or cloning an Email never overwrites the values already on that Email, even if those fields are blank on the clone source.

Unsubscribe settings
====================

.. image:: images/unsubscribe-settings.png
  :width: 600
  :alt: Screenshot showing Unsubscribe Settings Configuration in Mautic

.. vale off

* **Text for the {unsubscribe_text} token** -  Like the ``{webview_text}`` token,  this allows you to customize the **Unsubscribe** link.

  For example - Edit between the ``<a href="|URL|">`` and ``</a>`` tags. Don't change the URL as it's tokenized. If you add ``{unsubscribe_url}`` as a token in the Email, you won't see this text.

* **Disable unsubscribe link in header** - Select **Yes** to prevent Mautic from adding unsubscribe headers to Emails. When set to **No** - the default - Mautic automatically includes RFC 8058-compliant ``List-Unsubscribe`` and ``List-Unsubscribe-Post`` headers in Emails where you disable **Send to unsubscribed contacts**. Email clients that support this feature - such as GMail and Apple Mail - use these headers to display one-click unsubscribe capability.

* **Unsubscribed and resubscribed confirmation message** - If a Contact unsubscribes or resubscribes, this message displays on the page after the respective action. Don't edit the ``|EMAIL|`` or the ``|URL|`` token in the ``<a href>`` tag.

* **Show Contact preference settings** - Select **Yes** to direct the unsubscribe link to your configured Preference enter. If you haven't created a Preference Center, Mautic creates a default page based on the next 5 settings. The created page uses the default Theme for styling.

* **Show Contact Segment preferences** - Select **Yes** to allow a Contact to change which Segments they're part of on the Preference Center. Segments won't display on the Preference Center if they aren't active and public.

* **Show Contact frequency preferences** - Select **Yes** to allow an individual to limit the number of Marketing Messages they receive on each Channel from the Preference Center.

* **Show pause Contact preferences** - Select **Yes** to allow Contacts to turn-off messages from your Mautic account to their Email address for a specified date range. This action isn't a full unsubscribe action, and at the end of the date range, In this case, it sends the message again after the date range ends, as this isn't a full unsubscribe action.

* **Show Contact's Categories** - If you have Categories set for Contacts, Campaigns, Emails, etc., select Yes to allow the Contact to opt out of the Categories they choose from the Preference Center page.

* **Show Contact's preferred Channel option** - If you have multiple Channels available within your Mautic instance. For example; Email, ``SMS``, mobile push, web notifications, etc., Contacts can choose their preferred Channel. This can be useful if you are using the Marketing Messages feature of Mautic. More information about the Preference Center is available :doc:`here</contacts/preference_center>`.

* **Default Preference Center Landing Page** - Select a Landing Page to use as the global default Preference Center. When a Contact unsubscribes, Mautic applies this default to any Email that doesn't have its own Preference Center, including Emails you created before setting the default and Emails you've already sent. Mautic resolves the default at unsubscribe time rather than copying it onto each Email when you create it, so changing this setting immediately updates the Preference Center for every Email without its own selection. Emails that have a Preference Center selected always use that Page. If the default Landing Page is missing, unpublished, or no longer marked as a Preference Center, Mautic falls back to its standard unsubscribe behavior. Read the :doc:`/contacts/preference_center` section for more information.

* **Require email validation for unsubscribe** - Select **Yes** - the default - to route unsubscribe and resubscribe links through a confirmation page where the Contact must confirm their Email address before the action completes. This protects against abuse of leaked or forwarded links. Select **No** to let unsubscribe and resubscribe links complete the action directly on click and embed the Contact's Email address and a hash. You might choose **No** if the extra confirmation step affects deliverability or increases spam complaints for the Emails you send. See the :ref:`Unsubscribing section of the Email documentation <Unsubscribing>` for what the validation page does.

.. vale on

.. vale off

How to track opened Emails
==========================

.. vale on

Mautic automatically tags each Email with a tracking pixel image. This allows Mautic to track when a Contact opens the Email and execute actions accordingly. Note that there are limitations to this technology - the Contact's Email client supporting HTML and auto-loading of images, and not blocking the loading of pixels. If the Email client doesn't load the image, there's no way for Mautic to know the opened status of the Email.

By default, Mautic adds the tracking pixel image at the end of the message, just before the ``</body>`` tag. If needed, one could use the ``{tracking_pixel}`` variable within the body content token to have it placed elsewhere. Beware that you shouldn't insert this directly after the opening ``<body>`` because this prevents correct display of pre-header text on some Email clients.

It's possible to turn off the tracking pixel entirely if you don't need to use it, in the Global Settings.

.. vale off

How to track links in Emails
============================

.. vale on

Mautic tracks clicks of each link in an Email, with the stats displayed at the bottom of each Email detail view under the Click Counts tab.

.. vale off

How to collect link scanner diagnostics
=======================================

.. vale on

Corporate Email security gateways, such as Microsoft Defender Safe Links, open Emails and follow their links before the recipient sees them. Mautic can count these requests as real opens and clicks, and they can trigger Campaign decisions. Bot detection doesn't catch every scanner. To help design better detection, you can turn on scanner diagnostics. Mautic then records anonymous data about how requests reach your Emails, so you can study scanner behavior on your instance.

Scanner diagnostics don't block or ignore any request. Your open and click statistics, Campaign decisions, and Contact activity stay the same whether diagnostics are on or off.

Scanner diagnostics are off by default. To turn them on, navigate to **Configuration > Email Settings**, set **Collect email scanner diagnostics** to **Yes** in the **Message Settings** section, and click **Save & Close**. You can also add the following parameter to your ``config/local.php`` file, then clear the cache:

.. code-block:: php

   'email_scanner_diagnostics_enabled' => true,

When you turn on scanner diagnostics and set **Append tracking pixel into Email body?** to **Yes**, Mautic adds a hidden link at the end of each HTML Email it sends, after the tracking pixel. Recipients can't see or select the link. Link scanners follow every link in an Email, so a request to the hidden link strongly suggests a scanner. Some spam filters score hidden links, so watch your deliverability while diagnostics are on. The link opens ``/email/check/{hash}`` on your Mautic instance and returns an empty page. A request to it doesn't count as an open or a click, and doesn't appear in the Contact's activity. Mautic leaves the link out of the plain text version of the Email and out of the browser view that the ``{webview_url}`` token opens.

Mautic stores a record in the ``email_scanner_diagnostics`` database table for each request to the hidden link, each tracked link click, and each tracking pixel load. Each record contains:

* The type of request - ``honeypot`` for the hidden link, ``click``, or ``open``
* The Email, a hash that identifies the send, and the number of seconds between sending the Email and the request
* The link, for a click
* A hash of the IP address and its network prefix - ``/24`` for IPv4 and ``/48`` for IPv6 addresses
* The ``User-Agent`` header and a fixed list of other request headers, such as ``Accept``, ``Accept-Language``, and the ``Sec-Fetch-*`` headers
* Whether the request used a secure connection and whether Mautic's bot detection flagged it

The records don't contain a Contact ID or the full IP address. Mautic only records requests that it would track anyway. It skips these requests:

* Requests that :ref:`Automatic tracking filtering<automatic tracking filtering>` excludes
* Link clicks from logged-in Users
* Requests from Contacts who turned off activity tracking

If you set **Track link clicks** to **No** in the Tracking settings, Mautic doesn't record link clicks. It still records requests to the hidden link and tracking pixel loads. If you set **Anonymize IP** to **Yes** in the Tracking settings, Mautic doesn't record any diagnostics.

To summarize the records, run the ``mautic:email:scanner-diagnostics:export`` command. It compares sends where a scanner requested the hidden link with all other sends. For each group, the export lists counts, shares, and histograms. For example, it shows how many seconds after sending the first open and the first click arrived, and which headers each browser family left out. The export doesn't contain Contact, Email, or link IDs, hashes, IP addresses, network prefixes, or full ``User-Agent`` headers. It leaves out or merges any group with fewer sends than the minimum group size. The command writes the export to the screen or to a file and doesn't send it anywhere. Review the export before you share it. For example:

.. code-block:: bash

   php bin/console mautic:email:scanner-diagnostics:export --since=2026-01-01 --format=csv --output=scanner-diagnostics.csv

The command accepts these options:

* ``--since`` - only include requests from this date onward, in ``YYYY-MM-DD`` format, in Coordinated Universal Time
* ``--email-id`` - only include the Email with this ID
* ``--format`` - ``json``, the default, or ``csv``
* ``--min-group-size`` - the minimum number of sends a group needs to appear in the export. The default is ``5``.
* ``--output`` - write the export to this file instead of the screen

To delete old records, run the ``mautic:maintenance:cleanup`` command. It removes diagnostic records older than the number of days you set with ``--days-old``, together with the other data it cleans up. See :ref:`Clean up old data cron job<clean up old data cron job>`.

To stop collecting data, set **Collect email scanner diagnostics** to **No**. If you use ``config/local.php``, set ``email_scanner_diagnostics_enabled`` to ``false`` and clear the cache. Emails you send afterward don't contain the hidden link, and Mautic stops adding records.


Form settings
*************

.. image:: images/form-settings.png
  :width: 600
  :alt: Screenshot showing Form Settings Configuration in Mautic

.. vale off

* **Do not accept submission from these domain names** - To block Contacts with specific Email domains from submitting your Forms, enter those domains in the dialog box. Select an option on each Form you want to apply this block to. You can restrict either specific Email aliases that belong to a domain or an entire domain. To block the entire domain, you can use wildcards (*).
* **Enable form field auto-fill from contact data** - off by default. Keep this setting off unless your organization needs auto-fill and accepts the risk of exposing personally identifiable information in Forms. When it's off, Mautic hides the field-level 'Auto-fill data' option in the Form builder's :ref:`Behavior` tab, doesn't pre-fill Form Fields with a known Contact's data, and doesn't hide fields based on auto-fill data. When it's on, the field-level 'Auto-fill data' option appears and works as normal. When you upgrade, if at least one Form Field already uses auto-fill, Mautic turns this setting on automatically to preserve existing behavior; otherwise it stays off.
* **Track submitters on form submission** - on when you upgrade an existing installation, so Mautic keeps tracking submitters as before, and off on a new installation, so its Forms set no tracking cookies until you turn it on. Set this to **No** to stop tracking the people who submit any of your Forms, the same way **Kiosk mode** does for a single Form. Mautic still saves each submission. It links the submission to a Contact only when the Form maps fields to Contact or Company fields. If a mapped unique identifier, such as an Email address, matches an existing Contact, mapped fields and Form actions update that Contact; otherwise, Mautic creates a new Contact. A Form without mapped fields saves the submission without a Contact. Mautic doesn't set tracking cookies or store a device or IP address, including when it loads the Form. The submission's referrer keeps only the page address and the ``utm_campaign``, ``utm_source``, ``utm_medium``, ``utm_content``, and ``utm_term`` values, because other query parameters can identify the submitter. When the submission has at least one of these UTM tags, the **Record UTM Tags** Form action saves them to the Contact with that referrer, the Form's submission address without its query string, the submission date, and the referrer's host name, but not the browser's user agent. It ignores existing ``mtc_id`` and ``mautic_device_id`` cookies without refreshing them, so it doesn't link the submission to the Contact it already tracks in that browser or pre-fill the Form with that Contact's data. A Form inside a Focus Item doesn't track the submitter either.

.. vale on

Contact settings
****************

.. vale off

Multiple Company management
===========================

.. vale on

.. image:: images/contact_settings_multiple_companies_enable.png
   :width: 600
   :alt: Contact Settings section with the 'Enable Multiple Companies' toggle switch set to on.

This setting, when enabled, allows a Contact to link with more than one Company. It's beneficial for businesses that interact with clients across multiple Companies.
When you turn this off, a Contact can only link to one Company. This is ideal for businesses with simpler structures where each Contact only needs a single Company association.

Contact merge settings
======================

.. image:: images/contact-merge-settings.png
  :width: 600
  :alt: Screenshot showing Contact Merge Settings Configuration in Mautic

* **Merge by unique fields with operator** - You can determine which operator to use when merging fields if there is more than one unique identifier.

Contact list settings
=====================

.. image:: images/contact-list-settings.png
  :width: 600
  :alt: Screenshot showing Contact List Settings Configuration in Mautic

* **Columns** - Select from the left which fields appear on the Contact lists (when you go to Contacts in the Mautic and view the list).

To display the fields, select them from the left and move them to the right column, or remove from the right column if you don't want them to appear in the list.

Import settings
===============

.. image:: images/import-settings.png
  :width: 600
  :alt: Screenshot showing Import Settings Configuration in Mautic

* **Automatically import in the background if the CSV has more rows than defined** - If there are more than the specified number of rows in an import file, the CSV automatically sets to import in the background which requires a :ref:`Cron job<import Contacts Cron job>` to trigger. Set to 0 if you want to always import files in the background recommended for performance optimization.

Export settings
===============

.. image:: images/export-settings.png
  :width: 600
  :alt: Screenshot showing Export Settings Configuration in Mautic

.. vale off

* **Automatically export Contacts to CSV in the background** - If set to Yes, Mautic processes CSV exports of Contacts in the background and Mautic sends an Email with a link to download the file when it's processed.
* **Notify admins about contact exports** - When set to **Yes**, the default, admins get an in-app notification whenever any User requests a Contact export, plus a separate completion Email - without the download link - once the export finishes. When set to **No**, admins receive neither. This setting doesn't affect what the requesting User gets. They always receive the completion Email with the download link. It also doesn't change the export's audit log. Since it applies to background Contact exports, it only takes effect when you turn on **Automatically export Contacts to CSV in the background**.

.. vale on

Segment settings
****************

.. image:: images/segment-settings.png
  :width: 600
  :alt: Screenshot showing Segment Settings Configuration in Mautic

* **Show warning if Segment hasn't been rebuilt for X hours** - Every time a :ref:`Cron jobs<Segment Cron jobs>` runs, Segments are rebuilt. If there is an error that prevents a Segment from rebuilding, Mautic displays a warning message. This field allows you to configure the allowable length of time between rebuilds, after which the warning message appears.

Company settings
****************

Company merge settings
======================

.. image:: images/company-merge-settings.png
  :width: 600
  :alt: Screenshot showing Company Merge Settings Configuration in Mautic

* **Merge by unique fields with operator** - You can determine which operator to use when merging fields if there is more than one unique identifier.

Company list settings
=====================

.. image:: images/company_list_settings.png
   :width: 600
   :alt: Company list settings configuration showing available and selected columns for the Companies overview

* **Columns** - Manage the visible columns for Companies. Move fields from the left list to the right list to display them on the main Companies overview, or remove fields from the right list to hide them.

Queue settings
**************

Purpose of the queuing
======================

Mautic can optionally use a queuing mechanism for sending Emails. This feature is essential when running Mautic **at large scale**. It's planned to extend the tasks that can utilize queuing in the future.

When you enable queuing, Emails are no longer sent immediately - for example, within the browser - but instead, Mautic places them in a queue and sends them later using queue consumers - also known as workers. Using consumers helps to offload the workload of your server, and allows easier scaling of your Mautic instance.

Mautic doesn't use queues by default
====================================

A fresh instance of Mautic has **the queuing feature turned off** (the queue DSN configuration is ``"sync://"``) as shown in the following screenshot.

.. image:: images/queue-disabled.png
  :width: 600
  :alt: Queue turned off

How to enable the queuing
=========================

First you need to decide on a queuing transport to drive your queue. There are several options available at the moment. It's up to you to choose which one fits your needs the best.

**Currently available transports:**

* :ref:`Doctrine`
* :ref:`Redis`
* :ref:`AMQP`
* :ref:`Beanstalkd`
* :ref:`Amazon SQS`

Doctrine
--------
This transport is easy to setup as it doesn't require installing any additional extension.

It uses database table ``messenger_messages`` for storing messages - you can change the table name via options. The screenshot below shows the basic settings.

.. image:: images/queue-doctrine.png
  :width: 600
  :alt: Example of Doctrine transport

See :xref:`queue-doctrine-transport` for the complete list of configuration options.

Redis
-----
This transport requires the Redis PHP extension (>=4.3) and a running :xref:`Redis` server (^5.0). Once met, the typical configuration looks as follows.

.. image:: images/queue-redis.png
  :width: 600
  :alt: Example of Redis transport

See :xref:`queue-redis-transport` for the complete list of configuration options.

AMQP
----
The AMQP transport requires the AMQP PHP extension and a running AMQP service like :xref:`RabbitMQ` and a Composer dependency installed via ``composer require symfony/amqp-messenger``. See the screenshot below for an example of the configuration.

.. image:: images/queue-amqp.png
  :width: 600
  :alt: Example of AMQP transport

See :xref:`queue-amqp-transport` for the complete list of configuration options.

Beanstalkd
----------
The Beanstalkd transport requires a running :xref:`Beanstalkd` service and a Composer dependency installed via ``composer require symfony/beanstalkd-messenger``.
After installing the Composer dependency, you can fill in the configuration as follows.

.. image:: images/queue-beanstalkd.png
  :width: 600
  :alt: Example of Beanstalkd transport


.. vale off

See :xref:`queue-beanstalkd-transport` for the complete list of configuration options.

.. vale on

Amazon SQS
----------
The Amazon SQS transport is ideal when hosting your Mautic instance on AWS. You need to install a Composer dependency via ``composer require symfony/amazon-sqs-messenger``. See the example of the configuration below.

.. image:: images/queue-amazon-sqs.png
  :width: 600
  :alt: Example of Amazon SQS transport

See :xref:`queue-amazon-sqs` for the complete list of configuration options.

How to consume messages from the Queue
======================================

To start consuming the messages from the Queue, you need to run the following Symfony command.

.. code-block::

    php bin/console messenger:consume email

If you don't use Kubernetes in your environment, use a process manager like ``Supervisor`` or ``systemd`` to keep your worker/s running. More on this at :xref:`queue-consuming-messages`

Advanced setting
================

Retry strategy
--------------

When the processing of a message fails, Mautic sends the message back to the queue for another try. You can adjust this behavior in this section.
See :xref:`queue-retries-failures` for more details.

The screenshot below shows the default values.

.. image:: images/queue-retry-strategy.png
  :width: 600
  :alt: Retry strategy defaults

* **Max retries** - The maximum number of times Mautic retries a failed message before giving up. Set to ``0`` to turn off retries. Negative values aren't allowed. The default is ``3``.

* **Delay** - The initial delay in milliseconds before the first retry attempt. Negative values aren't allowed. The default is ``1000``, which is 1 second.

* **Multiplier** - The factor by which the delay increases after each retry attempt. For example, with a delay of 1000 ms and a multiplier of 2, the delays are 1000 ms, 2000 ms, 4000 ms, and so on. Values less than 1 aren't allowed. The default is ``2``.

* **Max delay** - The maximum delay in milliseconds between retry attempts. Set to ``0`` for no limit. Negative values aren't allowed. The default is ``0``.

Queue for failures
------------------

If a message fails all its retries, it's discarded by default. To avoid this happening, you can optionally configure a Queue for failures.

For more details see the documentation on :xref:`queue-saving-retrying-failed-messages`.

The screenshot below shows the example of configuring the failure queue using the Doctrine transport.

.. image:: images/queue-failures.png
  :width: 600
  :alt: Example of failure configuration

Notification settings
*********************

.. image:: images/campaign-notification-settings.png
  :width: 600
  :alt: Screenshot showing Campaign Notification Settings Configuration in Mautic

.. image:: images/webhook-notification-settings.png
  :width: 600
  :alt: Screenshot showing Webhook Notification Settings Configuration in Mautic

If a Campaign or Webhook is automatically deactivated because of a high volume of errors, Mautic sends a notification alerting Users.

* **Send notification to author** - Set this field to Yes to send an Email notification to the User who created the deactivated Campaign or Webhook. Deleted Users don't receive notifications.

.. vale off

Landing Page settings
*********************

.. vale on

.. image:: images/landing-page-settings.png
  :width: 600
  :alt: Screenshot showing Landing Page Settings Configuration in Mautic

* **Show Category in Page URL?** - If you use Categories, the Landing Page's associated Category displays in the URL if you select Yes.

* **Analytics script** - To track Landing Page visits and activity in other platforms such as Google Analytics, add those tracking scripts here.

.. vale off

Privacy Centre settings
***********************

.. vale on

The Privacy Centre controls which external services receive data about your Contacts. To open it, go to **Settings** > **Configuration** and select **Privacy Centre**.

Third-party services
====================

* **Load profile images from Gravatar** - Select **Yes** to show Contact profile images from :xref:`Gravatar`. To find each image, Mautic sends Gravatar a hash of the Contact's Email address. When set to **No**, Mautic shows a default placeholder image instead and sends nothing to Gravatar. This setting is **No** by default.

  The setting applies wherever Mautic would otherwise show a Gravatar image, including Contact records, Contact cards, and global search results for Contacts. It doesn't affect User avatars, custom profile images that you upload, or images from social Plugins.

.. note::

   After you upgrade to a Mautic version that includes the Privacy Centre, profile images that Mautic loaded from Gravatar show the default placeholder until you set **Load profile images from Gravatar** to **Yes**.

Tracking settings
*****************

Mautic tracking settings
========================

.. image:: images/tracking-settings.png
  :width: 600
  :alt: Screenshot showing Tracking Settings Configuration in Mautic

* **Tracking code** - Insert this code on any page you would like to have tracked in Mautic before the ending ``</body>`` tag.

.. note:: 

    The default tracking code provided in a new instance updates and changes after you set up a new custom domain or when you make changes to an existing one. You must use the new tracking code that reflects the new or edited custom domain. If you are using the Plugin for WordPress, Drupal, or Joomla, re-enter your account information in the Plugin.

.. vale off

* **Anonymize IP** - Select **Yes** to not store full IP addresses for your visitors/Contacts. This setting aids customers in achieving General Data Protection Regulation compliance.

* **Identify visitors by IP** - Select **Yes** to use the IP address to identify Contacts. It's possible to track unidentified visitors with the same IP address as an existing Contact. This may result in undesirable outcomes with large Companies who use the same externally facing IP address.

* **Do Not Track 404 error for anonymous Contacts** - Select **Yes** to not track page hits on any 404 error page tracked by the tracking code. This option helps prevent filling your logs with hits from bots.

* **Append Segment IDs to Tracking URLs** - Select **Yes** to enable Mautic to append Segment IDs to the tracking URLs in Emails sent from Mautic. This allows Mautic to track which Segment a Contact belongs to when they click a link in an Email.

* **Record aggregate analytics** - Aggregate analytics are totals that Mautic doesn't link to any Contact, such as the number of submissions a Form receives. Mautic sets this to **Yes** by default. Select **No** to stop recording these totals in the features that support this setting. This setting doesn't change how Mautic tracks Contacts.

* **Track asset downloads** - The value that new Assets start with for their own **Track downloads** option. This setting is **Yes** by default. Changing it doesn't change existing Assets. Each Asset follows its own **Track downloads** option, so an Asset set to **Yes** tracks downloads even when this setting is **No**. For more information, see :doc:`/components/assets`.

  When an Asset's **Track downloads** option is **No**, Mautic still serves the file, but it doesn't use the Email or Form link, or existing ``mtc_id`` and ``mautic_device_id`` cookies, to recognize the Contact. It also doesn't set tracking cookies, store an IP address, or record the download on a Contact, so the download doesn't trigger the **Downloads asset** Campaign decision or the **Downloads an asset** Point Action. When Mautic sends an Asset as an Email attachment, it doesn't record the send on the Contact either.

  Mautic still counts these downloads. Downloads from the Asset's link add to the Asset's **Total downloads**, but not to its **Unique downloads**. Downloads from bots, from addresses in **List of IPs not to track Contacts with**, and from ``HTTP HEAD`` or speculative loading requests don't count. For more information, see :ref:`Automatic tracking filtering<automatic tracking filtering>`. Download counts are aggregate analytics, so the **Record aggregate analytics** setting controls them, not this one.

  The **Track downloads** option covers only the download. When Mautic tracks the links in an Email, a click on a link to an Asset still passes through Mautic's link tracking first. Mautic records that click on the Contact and can set tracking cookies before it serves the file.

.. vale on

.. note:: 

  * The tracking code automatically detects the Preferred Timezone and Preferred Locale fields.
  * Landing Pages including 4-byte UTF-8 characters, such as emojis and some Chinese or other non-Latin characters, in the Landing Page title or URL aren't tracked on a Contact's activity history in Mautic. Mautic tracks all Latin characters used in English and other western languages which are of 1-byte.

Automatic tracking filtering
============================

.. vale off

To keep your analytics focused on real people, Mautic automatically excludes certain requests from tracking. When a request matches any of the conditions below, Mautic doesn't record the page hit, Email open, Asset download, or Contact tracking activity:

.. vale on

.. vale off

* **Bots and crawlers** - Requests Mautic identifies as bots through the IP and User Agent filtering described in :ref:`Miscellaneous Settings<miscellaneous settings>`.
* **HEAD requests** - Requests that use the ``HTTP HEAD`` method, which monitoring and uptime tools commonly send.
* **Speculative loading requests** - The prefetch and prerender requests browsers make to load links a visitor hasn't actually opened.
* **Global Privacy Control signals** - Requests that send a ``Sec-GPC: 1`` header. Honoring this signal is a legal requirement under privacy laws such as the California Consumer Privacy Act.
* **Do Not Track signals** - Requests that send a ``DNT: 1`` header.

.. vale on

This filtering is always on, and you can't turn it off. Because Mautic doesn't track these requests, it doesn't create anonymous Contacts for them, so your analytics reflect genuine human engagement and respect visitor privacy preferences.

.. vale off

Asset downloads from visitors who send a Do Not Track or Global Privacy Control signal still count toward the Asset's total downloads, without any link to the visitor, when **Record aggregate analytics** is set to **Yes**. Downloads from bots, from IP addresses excluded from tracking, or from ``HTTP HEAD``, prefetch, and prerender requests still don't count. For details, see :ref:`Asset download counts<asset download counts>`.

.. vale on

Form submissions from visitors Mautic doesn't track
---------------------------------------------------

Visitors whose requests match these conditions can submit Forms. Mautic saves each submission and uses the Form's mapped Contact and Company fields to update the matching Contact, or to create a new one. To respect the visitor's privacy, Mautic doesn't:

* Link the submission to the Contact that Mautic already tracks in the visitor's browser
* Store an IP address or device ID with the submission or the Contact
* Record an IP address in the Contact's audit log, Points log, or Campaign event logs for changes the submission causes
* Set tracking cookies such as ``mtc_id`` and ``mautic_device_id``

From the submission's referrer URL, Mautic removes the fragment and every query parameter except the UTM parameters, because these parts of the URL can carry identifiers.

.. vale off

A submission from these visitors that doesn't map any Contact or Company fields isn't linked to a Contact. Without a Contact, the submission doesn't add anyone to the Form's Campaigns, trigger the **Submits form** Campaign decision, or change Points through the **Submits a form** Point Action.

.. vale on

Forms in **Kiosk Mode** with **Protect visitor privacy** selected handle every submission this way, whatever the visitor's request.

Facebook pixel
==============

.. image:: images/facebook-pixel-settings.png
  :width: 600
  :alt: Screenshot showing Facebook Pixel Settings Configuration in Mautic

* **Facebook Pixel ID** - Enter your Facebook Pixel ID and select the options you'd like to use the pixel for.

* **Enabled on your tracking Landing Page** - Select Yes to have Mautic append the Facebook Pixel to the Mautic tracking code to track Landing Pages where the tracking code exists.

* **Enabled on Mautic Landing Page** - Select Yes to have Mautic add the Facebook Pixel to Mautic Landing Pages.


Google analytics
================

.. image:: images/google-analytics-settings.png
  :width: 600
  :alt: Screenshot showing Google Analytics Settings Configuration in Mautic

* **Google Analytics ID** - Enter your Google Analytics ID and select the options you'd like to use the pixel for.

* **Enabled on your tracking Landing Page** - Select Yes to have Mautic append the Google Analytics script to the Mautic tracking code to track Landing Pages where the tracking code exists.

* **Enabled on Mautic Landing Page** - Select Yes to have Mautic add the Google Analytics script to Mautic Landing Pages.

* **Enabled IP** ``Anonymization`` - For subscribers sensitive to General Data Protection Regulation or other data privacy laws and regulations, select Yes to anonymize the IP address of web visitors before sending it to Google Analytics.* 

Report settings
***************

.. image:: images/report-settings.png
  :width: 600
  :alt: Screenshot showing Report Settings Configuration in Mautic

* **Always quote data in CSV export** - Select Yes to wrap each Mautic field in double quotation marks when exported to a CSV file. For example: ``"First Name",”Last Name”,””, "some text"``.

Text message settings
*********************

.. image:: images/text-message-settings.png
  :width: 600
  :alt: Screenshot showing Text Message Settings Configuration in Mautic

* **Select default transport to use** - If you have configured a delivery service for SMS messages, select the service here to send messages. You must configure a delivery service before selecting it here.

User/Authentication settings
****************************

.. vale off

.. _openid connect configuration options:

OpenID Connect settings
=======================

.. vale on

Use these settings to let Users log in through an OpenID Connect provider. For setup steps and how Users log in, see :ref:`OpenID Connect <OpenID Connect authentication>`.

* **Enable** - Turns OpenID Connect login on or off. The other settings in this section are available only when you set this to **Yes**. Turning OpenID Connect off keeps the other settings and the links between Users and their provider accounts.

  .. vale off

* **Require users to authenticate with OpenID** - When on, Users must log in through the provider before they can use Mautic. Users who log in with a Mautic username and password must link their account to the provider first.

* **Allow new user registration** - When on, Mautic creates a User the first time someone logs in with a provider account that doesn't link to any Mautic User.

* **Role for new users** - The Role Mautic assigns to Users it creates through OpenID Connect. Required when **Allow new user registration** is on. For more information, see :doc:`Users and Roles</users_roles/managing_roles>`.

* **Client URL** - The URL of your OpenID Connect provider, also called the issuer URL. Changing this value deletes the links between all Mautic Users and their provider accounts.

  .. vale on

* **Client ID** - The client ID of the app you created for Mautic in the provider.

* **Client Secret** - The client secret of that app. After you save, Mautic doesn't show the secret again. Leave the field empty to keep the saved secret.

* **Identifier field** - The provider claim that uniquely identifies each account. The default is ``sub``. Changing this value deletes the links between all Mautic Users and their provider accounts.

SAML/SSO settings
=================

.. image:: images/SMAL-settings.png
  :width: 600
  :alt: Screenshot showing SAML/SSO Settings Configuration in Mautic

* **Identity provider metadata file** - Upload the metadata XML file from your Identity Provider (IDP) here.

* **Default Role for created Users** - You can select one of those Roles as the default for Users created using Single Sign-On by creating :doc:`User Roles</users_roles/managing_roles>` in the Roles section of the settings panel. If empty, Single Sign-On won't create any Mautic Users. See :doc:`Users and Roles</users_roles/managing_roles>`.

Enter the names of the attributes the configured IDP uses for the Mautic User fields. Match the field name from your identity provider to the field name Mautic uses for User creation.

* **Email**
* **First name**
* **Last name**
* **Username**

Use a custom X.509 certificate and private key to secure communication between Mautic and the IDP. 

Upload your:

* **X.509 certificate**
* **Private key**

Enter your **Private key encryption password**

Webhook settings
****************

.. image:: images/webhook-settings.png
  :width: 600
  :alt: Screenshot showing Webhook Settings Configuration in Mautic

* **Queue Mode** -  Select how to process Webhook events. The process immediately executes the Webhook event as soon as it arrives. The queue mode improves performance by only adding the event to the queue and requires processing by a :ref:`Cron command<Webhooks Cron job>`.

* **Order of the queued events** - Process the events in chronological or reverse chronological order if a Webhook has a queue of multiple events.
  
Social settings
***************

.. image:: images/social-settings.png
  :width: 600
  :alt: Screenshot showing Social Settings Configuration in Mautic

* **Twitter Handle Field** - This field stores the Twitter username for Users added to Mautic through Social Monitoring.

Support Mautic menu item
************************

Mautic shows a **Support Mautic** item in the main navigation menu. Selecting it opens ``https://mau.tc/support`` in a new browser tab, where you can learn how to support the project. Mautic shows this item by default.

To hide the **Support Mautic** menu item - for example, if you run Mautic for clients and prefer not to show it - add the following line to your ``config/local.php`` file:

.. code-block:: php

  'support_mautic_enabled' => false,

Then clear the cache with the ``bin/console cache:clear`` command. To show the item again, set this value back to ``true`` or remove the line, and clear the cache.
