.. vale off

Faraz SMS
#########

.. vale on

:xref:`Faraz SMS` is an SMS service for sending text messages to mobile numbers in Iran. Connect Mautic to Faraz SMS to send Text Messages to your Contacts through it. For more information about Text Messages, see :doc:`/channels/sms`.

.. vale off

Set up Faraz SMS
****************

.. vale on

Before you start, get the following from your Faraz SMS account:

* A sender line - the numeric phone number that Faraz SMS sends your messages from, such as ``3000505``
* An API key

To connect Mautic to Faraz SMS:

#. In Mautic, go to **Settings** - cog icon > **Plugins**.

#. Open the **Faraz SMS** Plugin.

#. On the **Enabled/Auth** tab, enter your sender line in the **Faraz SMS sender line** field. Enter digits only.

#. Enter your API key in the **Faraz SMS API key** field.

#. Set the **Active** switch to **Yes** and save the Plugin configuration.

After you activate the Plugin, **Channels > Text Messages** appears in the Mautic menu.

If you also use another SMS service, such as :doc:`/plugins/twilio`, select Faraz SMS as the transport that Mautic sends Text Messages with. Go to **Settings** - cog icon > **Configuration** > **Text Message Settings** and select **Faraz SMS** in **Select default transport to use**.

Phone numbers Faraz SMS sends to
********************************

Faraz SMS sends Text Messages only to Iranian mobile numbers. Mautic sends to the number in the Contact's **Mobile** field, or the **Phone** field when **Mobile** is empty.

Mautic accepts the number with the ``+98``, ``0098``, or ``98`` country code, or in the local format that starts with ``09``, such as ``+989121234567`` or ``09121234567``. Mautic removes spaces, hyphens, and parentheses before it sends. If a Contact's number isn't an Iranian mobile number, Mautic doesn't send the Text Message to that Contact.

.. vale off

Faraz SMS limitations
*********************

.. vale on

* The Faraz SMS transport doesn't support MMS, so send Text Messages without images through it.
* Mautic doesn't receive replies to Text Messages sent through Faraz SMS. Contacts can't unsubscribe by replying ``STOP``, and Campaign decisions that act on replies don't run for these messages.
