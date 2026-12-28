.. vale off

Salesforce
##########

.. vale on

Visit the :xref:`Knowledgebase article on Salesforce` for details on how to configure the Salesforce integration.

Authorize through your Salesforce domain
****************************************

Mautic protects the Salesforce login with Proof Key for Code Exchange, which Salesforce requires for new connected apps. Salesforce can also require apps to log in through your organization's own domain. If your organization requires this, Mautic can't connect through ``login.salesforce.com`` or ``test.salesforce.com``.

.. vale Google.FirstPerson = NO

To authorize through your organization's domain instead, set the **Salesforce My Domain** field in the Plugin configuration.

#. Go to **Settings > Plugins** and select the **Salesforce** Plugin.
#. In the **Salesforce My Domain** field, enter your organization's My Domain name, such as ``mycompany``, or its full address, such as ``mycompany.my.salesforce.com``. For a sandbox, enter the sandbox's address, such as ``mycompany--test.sandbox.my.salesforce.com``.
#. Click **Authorize App**, or **Reauthorize App** if you've already connected Mautic to Salesforce, and log in to Salesforce.

.. vale Google.FirstPerson = YES

.. vale off

The field only accepts a My Domain name or an address that ends in ``.my.salesforce.com`` or ``.lightning.force.com``. If you enter another address, such as ``login.salesforce.com``, Mautic shows this error: 'The Salesforce My Domain is not valid. Enter a name such as mycompany, or the full address such as mycompany.my.salesforce.com.'

.. vale on

When you set this field, Mautic uses your organization's domain instead of the **This a Sandbox account** option to choose where to authorize. Reauthorize the Plugin each time you change the field. If you leave the field empty, Mautic authorizes through ``login.salesforce.com``, or ``test.salesforce.com`` for a sandbox account.
