MailChimp
#########

This Plugin adds Contacts to MailChimp lists when a Campaign, a Form, or a Point Trigger runs an action that pushes Contacts to MailChimp.

Authorize
*********

Get MailChimp API key
=====================

#. Create a MailChimp account.
#. Go to **Account** > **Extras** > **API Keys** and create a new one.

   |

   .. image:: images/plugins_mailchimp_create_api_key_1_and_2.png
      :width: 800
      :alt: MailChimp account screen with arrows pointing at the Extras menu and its API keys option
      :align: center

   |

   .. image:: images/plugins_mailchimp_create_api_key_3a.png
      :width: 400
      :alt: Your API keys section in MailChimp with an arrow pointing at the Create A Key button
      :align: center

   |

   .. image:: images/plugins_mailchimp_create_api_key_3b_and_3c.png
      :width: 400
      :alt: Name New API Key screen in MailChimp with arrows pointing at the API Key Name field and the Generate Key button
      :align: center

   |

#. Copy the created API Key.

.. vale off

Configure the Plugin
********************

#. Go to **Settings** > **Plugins** and select **MailChimp**.

   |

   .. image:: images/plugins_mailchimp_plugins_list.png
      :width: 800
      :alt: Manage Plugins page with the Plugins item in the Settings menu and the MailChimp Plugin highlighted
      :align: center

   |

#. On the **Enabled/Auth** tab, set **Is Enabled?** to **Yes**.
#. Paste the API key in the **API Key** field.

   |

   .. image:: images/plugins_mailchimp_enabled_auth.png
      :width: 400
      :alt: MailChimp Plugin's highlighted Enabled/Auth tab with the enable switch set to Yes and an API key entered
      :align: center

   |

#. On the **Features** tab, select **Triggered action push contacts to integration**.
#. Click **Save & Close**.

   |

   .. image:: images/plugins_mailchimp_features.png
      :width: 400
      :alt: MailChimp Plugin's highlighted Features tab with the push feature selected
      :align: center

   |

.. vale on

Mautic asks for the API key only when you enable the Plugin. If you connected MailChimp through the OAuth authorization of an earlier Mautic version, Mautic keeps using that connection, and you can save the settings without an API key.

.. vale off

Push Contacts to MailChimp
**************************

.. vale on

Each push action has its own MailChimp list and field mapping, so different Campaigns, Forms, and Point Triggers can add Contacts to different lists.

.. vale off

#. Add a **Push contact to integration** action to a Campaign, a Form, or a Point Trigger.

   |

   .. image:: images/plugins_mailchimp_campaign_action_list.png
      :width: 400
      :alt: Campaign Builder Actions list with the push action highlighted
      :align: center

   |

#. Select **MailChimp** as the Integration.
#. In **List**, select the MailChimp list to add the Contacts to. The form lets you save the action without a list, but every push from the action then fails.
#. Set **Enable double opt in** and **Send welcome email** to **Yes** or **No**.
#. For each MailChimp field, select the Mautic field that provides its value. You must map a field to **Email**.
#. Click **Add**.

   |

   .. image:: images/plugins_mailchimp_push_action.png
      :width: 400
      :alt: Push action settings with the MailChimp Integration, the list, the opt-in and welcome Email switches, and the Email field mapping highlighted
      :align: center

   |

.. vale on

If you don't have a list in MailChimp yet, create one in MailChimp before you add the action. The field mapping shows the merge fields of the list you select, and it reloads when you select another list. Besides Contact fields, you can map a MailChimp field to these values:

.. vale off

* **Contact ID**
* **Contact's timeline link**
* **Do not contact by email** - ``1`` if the Contact doesn't accept Emails from Mautic, or ``0`` if they do

.. vale on

If MailChimp requires a field and the Contact has no value in the Mautic field mapped to it, Mautic sends 'Unknown' for that field.

The list options control how MailChimp handles the Contact:

.. vale off

* **Enable double opt in** - MailChimp sends a confirmation Email, and the Contact must confirm before joining the list. Until then, MailChimp lists the Contact as pending.
* **Send welcome email** - Mautic asks MailChimp to send its welcome Email to the Contact. MailChimp decides whether to send it.

.. vale on

If the action has no list, the Contact has no value in the field mapped to **Email**, or MailChimp rejects the Contact, the push fails. In a Campaign, the action fails and the reason appears on the failed event. Form and Point Trigger actions don't show the reason.

If the Contact is already a member of the list, the push succeeds, but Mautic doesn't update the member's fields in MailChimp.
