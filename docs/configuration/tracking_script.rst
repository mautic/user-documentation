.. vale off

Tracking script
###############

.. vale on

After installation and setup of the :doc:`/configuration/cron_jobs` you're ready to begin tracking Contacts. You need to add a piece of JavaScript to the websites for each site you wish to track through Mautic.

This is a straightforward process. You can add this tracking script to your website template file, or install a Mautic Integration for the more common content management system platforms.

To open **Tracking Settings**:

#. Click the settings wheel in the top right corner to open the **Settings** menu
#. Go to **Configuration**
#. Select **Tracking Settings**.

See :doc:`/configuration/settings` for more information about the Configuration area. Copy the exact code from **Tracking Settings** in the Global Configuration. Place the **Full tracking** script or the essential script just before the closing ``</body>`` tag. The tracking add-on is the exception: run it from your consent manager's callback after the visitor consents, as described in the :ref:`Consent-managed tracking` section below.

Mautic offers two setup options:

* A single all-in-one script
* Two separate scripts for consent-managed setups.

Mautic tracks Landing Pages automatically, so you only need these scripts on third-party websites.

.. vale off

Choosing a tracking setup
*************************

.. vale on

**Tracking Settings** presents both options as tabs. Pick the one that matches how your site handles consent:

* **Full tracking**: use this when there's no separate consent gate, or when you handle consent elsewhere. It loads Contact tracking immediately.
* **Consent-managed**: use this when a consent manager gates tracking and cookies. For every visitor, the essential script keeps the Dynamic Content fallback content, the default content you configure, visible and initializes Forms inside those fallback slots. Personalized Dynamic Content and Contact tracking wait until the visitor consents.

.. vale off

Full tracking
*************

.. vale on

The **Full tracking** tab gives you a single all-in-one script. It loads the essential runtime, then the tracking add-on, so it starts tracking Contacts immediately. Use it when your site has no separate consent gate, or when you handle consent elsewhere. This behaves like all-in-one tracking has always worked.

Copy the exact code from the **Full tracking** tab in **Tracking Settings**. The copied snippet already contains your instance's Site URL.

Existing ``/mtc.js`` embeds keep working unchanged, so you don't need to update sites that already use them.

.. vale off

Consent-managed tracking
************************

.. vale on

The **Consent-managed** tab gives you two snippets that you use together, and the loading order matters. The essential script loads first and runs safely before the visitor consents. The tracking add-on runs later, only after the visitor grants consent.

.. note::

   .. vale off

   Separately embedded Focus Items track views and interactions independently of Mautic website tracking. Loading only the essential script doesn't turn off Focus Item tracking, so you still need to manage consent separately for those Focus Items. See :doc:`/channels/focus_items` for how to embed a Focus Item on your website.

   .. vale on

Essential script
================

.. vale off

The essential script loads Mautic's essential features without visitor tracking. It keeps Dynamic Content fallback content visible until both scripts load, and it initializes Forms inside those fallback slots. Forms embedded directly on the page work independently of the tracking scripts, so they aren't affected by the visitor's consent state. It doesn't track Contacts, set cookies, store data in the browser, or send identifying requests. That makes it safe to place on the page before the visitor consents.

Copy the exact snippet from the **Essential script** block under **Before consent** on the **Consent-managed** tab. Before consent, it shows :doc:`/components/dynamic_web_content` fallback content and initializes :doc:`/components/forms` in those fallback slots for every visitor; personalized Dynamic Content begins only after both scripts load.

.. vale on

Tracking add-on script
======================

.. vale off

The tracking add-on adds the identity and tracking layer:

* Contact tracking
* Page-view events
* Analytics Integrations such as Google Analytics and Facebook Pixel.

You run this snippet from your consent manager's callback, after the visitor consents. The add-on is self-deferring. It runs immediately if the essential runtime is already ready, and otherwise waits for the essential-ready signal on its own before running and queuing the initial page view. You don't have to time this manually. This handoff is typically configured inside your consent or cookie-management platform, or handled by a developer, so if you're a non-developer, this is the step to hand off along with the exact snippet.

.. vale on

.. warning::

   Only place the tracking add-on when you also load the essential script. If you place the add-on without the essential script, it has nothing to wait for, never runs, and Mautic tracks nothing. Always load the essential script first.

.. vale off

Copy the exact snippet from the **Tracking add-on** block under **After consent** on the **Consent-managed** tab.

.. vale on

Loading order
=============

Follow this order in a consent-managed setup:

.. vale off

#. Load the essential script. It's safe to place before the visitor consents.
#. After your consent manager records consent, load the tracking add-on.
#. The tracking add-on automatically waits for the essential script to finish loading, then queues the initial page view—you don't need to time this yourself.

.. vale on

.. vale off

Withdrawn consent
=================

.. vale on

When a visitor withdraws tracking consent, have your consent manager call ``MauticJS.withdrawTrackingConsent()`` in the browser. Mautic then stops recognizing the visitor's browser:

* Tracking stops on the current webpage.
* Mautic expires the tracking cookies on its own domain. It also removes the tracking ID from that browser's device, so the old device ID no longer identifies the Contact.
* The tracking script removes the Contact ID from your website's cookies and local storage straight away. It removes the device ID after Mautic confirms the withdrawal or after the script has sent it. If the script can't send the withdrawal at all, it keeps the device ID, so your consent manager can call the function again.

The visitor might withdraw consent while the tracking script is still recording their visit to the current webpage. The script might record it with a request or with the tracking image. The script then waits for Mautic's answer before it sends the withdrawal. That way, Mautic also forgets the device that this answer sets. If Mautic doesn't answer within 10 seconds, the script cancels the recording and sends the withdrawal. A late answer then can't make Mautic recognize the browser again. If the visitor leaves the webpage before the script sends the withdrawal, the script sends it as the webpage closes.

Mautic doesn't change the Contact's other devices. Mautic can track several browsers that the same Contact uses on one computer or phone as a single device. In that case, withdrawing consent in one of these browsers also stops Mautic from recognizing the others on that device.

The function is part of the tracking add-on. It's only available where the tracking add-on or the **Full tracking** script has loaded. If the tracking add-on isn't loaded, your consent manager can send a ``POST`` request to ``/mtc/withdraw`` on your Mautic instance instead. Mautic can only expire the cookies on its own domain. In that case, your consent manager also needs to remove ``mtc_id`` and ``mautic_device_id`` from your website's cookies and local storage. As with the tracking add-on, a developer or your consent platform usually sets this up.

Your website might be on a different domain than Mautic, with **Restrict Domains** set to **Yes** in the :ref:`CORS settings <CORS Settings>`. If so, add your website's domain to **Valid Domains**. Otherwise, the browser blocks Mautic's answer to the withdrawal request. The tracking script then sends the withdrawal again in a way that needs no answer. Mautic still stops recognizing the browser, and the script removes the device ID from your website, even though Mautic can't confirm the withdrawal.

Withdrawal stops tracking only on the current webpage. Neither Mautic nor the tracking script remembers the visitor's choice. The visitor might reload the webpage or open another one that loads the tracking add-on or the **Full tracking** script. Mautic then tracks the browser again as a new anonymous visitor. To keep tracking off, set up your consent manager to remember the visitor's choice. It then mustn't load the tracking add-on or the **Full tracking** script until the visitor consents again.

What Mautic keeps
-----------------

Withdrawing consent only stops Mautic from linking the browser to the Contact. It doesn't delete any data, and Mautic doesn't record the withdrawal. Mautic keeps the Contact and the activity it already recorded for that Contact, including:

* Hits on tracked pages, which still hold the old device ID
* IP addresses
* Form submissions
* Asset downloads

This data stays until you delete the Contact or remove the data yourself.

Where withdrawal applies
------------------------

Your consent manager can only keep tracking off on pages of your website, where it controls whether the tracking script loads. It can't stop tracking on Mautic Landing Pages or through tracked links:

* Mautic records every Landing Page view on the server, and Landing Pages load the tracking script themselves. If the visitor opens or reloads a Landing Page after withdrawing consent, Mautic tracks the browser again, whatever your consent manager does.
* Mautic records clicks on tracked links on the server.

You might set **Identify visitors by IP** to **Yes** in the :ref:`Mautic tracking settings`. Then Mautic can link the browser's next visit from the same IP address back to the old Contact.
