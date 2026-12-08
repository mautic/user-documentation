Plugin resources
################

Mautic Plugins are installable packages which can extend Mautic feature or integrate it with another system. You can find more information about how to create a Mautic Plugin on the :xref:`Mautic Plugins` section in the Developer Documentation.

You can find the Plugins in the right Admin menu.

.. image:: images/plugins.png
  :width: 800
  :alt: Screenshot of Plugins settings

.. vale off

On the Plugins page, Mautic lists enabled Integrations in the **Enabled integrations** section at the top. All other Plugins appear in the **Other plugins** section below it. Both sections list cards in alphabetical order. When you turn an Integration's **Active** switch on or off and click **Save** or **Save & Close**, its card moves to the matching section.

Install Plugins
***************

.. vale on

If you are on a freshly installed Mautic instance, there is a chance that you don't have the default Plugins installed yet. Click on the **Install/Upgrade Plugins** button in the top right corner and all the Plugins should appear.

.. image:: images/install-plugins.png
  :width: 800
  :alt: Screenshot of install Plugins

If you're trying to install a new Plugin that didn't come with the original Mautic installation files and it doesn't appear after you click **Install/Upgrade Plugins**, clear your Mautic cache - using the command at the :doc:`command line</configuration/command_line_interface>` - and try the **Install/Upgrade Plugins** button again.

.. vale off

Testing Integrations
********************

How to test an Integration
==========================

.. vale on

If you want to test an Integration Plugin to ensure that it's configured properly, you have three options for how to do that. An Integration can push a Contact via these actions:

* The **Campaign Builder** has the *Push Contact to Integration* action which can be used in the Campaign configuration.

* **Forms** include the **Push Contact to Integration** action, which triggers after a Form submission.

* The **Points Trigger** has the *Push Contact to Integration* action which can be triggered when a Contact achieves a configured point limit.
  
Use any of those actions to test the Plugin and see if the Contact appears in the Integration. Here is an example of how you can configure the Form action:

.. image:: images/push-integration.png
  :alt: Screenshot of push Integration

1. Create a Form with some fields. For example, an ``email`` and a ``firstname`` field.

2. Add the Push Contact to Integration action. For example, ``Hubspot CRM``.

3. Browse to the Form's public URL ``https://example.com/form/[formID]``

4. Fill in the fields with sample Contact information and submit

5. Ensure that the Integration created the new Contact.

.. vale off

Troubleshooting Plugins
-----------------------

.. vale on

If the ``firstname`` value wasn't saved to the Integration:

#. Edit the Form Field and confirm that **Save result?** shows **Yes** on its **General** tab.

#. On the field's **Mapped Field** tab, confirm the field maps to the Contact field **First Name**.

#. Verify the Integration field mappings.

.. vale off

Field mapping 
*************

.. vale on

The **Contact Mapping** tab lists the available fields from an Integration. Integrations that sync Companies also show a **Company Mapping** tab.

You have to select the Mautic Contact Field equivalent so each field gets the right value.

.. note:: 

    You don't have to map every field. Map only those you want to push into the Integration.
