.. vale off

Salesforce
##########

.. vale on

Visit the :xref:`Knowledgebase article on Salesforce` for details on how to configure the Salesforce integration.

Authorize through your Salesforce domain
****************************************

Salesforce can require apps to log in through your organization's own domain. It can also require them to use Proof Key for Code Exchange. If your organization requires this, Mautic can't connect through ``login.salesforce.com`` or ``test.salesforce.com``.

.. vale Google.FirstPerson = NO

To authorize through your organization's domain instead, set the **Salesforce My Domain** field in the Plugin configuration.

#. Go to **Settings > Plugins** and select the **Salesforce** Plugin.
#. In the **Salesforce My Domain** field, enter your organization's My Domain, such as ``mycompany.my.salesforce.com``. For a sandbox, enter the sandbox's domain, such as ``mycompany--test.sandbox.my.salesforce.com``.
#. Click **Authorize App**, or **Reauthorize App** if you've already connected Mautic to Salesforce, and log in to Salesforce.

.. vale Google.FirstPerson = YES

When you set this field, Mautic uses your organization's domain instead of the **This a Sandbox account** option to choose where to authorize. Reauthorize the Plugin each time you change the field. If you leave the field empty, Mautic authorizes through ``login.salesforce.com``, or ``test.salesforce.com`` for a sandbox account.
