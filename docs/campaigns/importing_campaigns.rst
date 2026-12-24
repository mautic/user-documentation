Importing Campaigns
###################

The import feature allows you to add pre-configured Campaigns to your Mautic instance using ZIP files that contain all the relevant data needed to construct a Campaign.

.. vale off

Importing a Campaign
********************

.. vale on

You can import a Campaign in three ways.

1.\ Using Mautic instance
=========================

#. Click on the **Campaigns** menu to view existing Campaigns.

#. Click the **Options** button that resembles a cog icon in the top-right corner.

#. Select **Import** from the dropdown menu.

   |

   .. image:: images/import_campaign.png
      :alt: Highlight of Campaign menu, Options button, and Import option in the Mautic Campaigns section

   |

#. Choose the Campaign ZIP file\* you wish to import, then click the **Upload** button.

   |

   .. image:: images/upload_zip_file.png
      :alt: The Choose file and Upload buttons to import Campaigns

   |

   .. tip::

      \* Use a ZIP file created from the Mautic export function - **recommended**. This ensures inclusion of Campaign data, external Assets, and Dynamic Content.
#. Select **Actions** option from the dropdown menu for the **Campaign** and **Segment** entities. Choose either **Update entity** or **Create new entity**.

   These options appear when the import process detects existing Campaigns or Segments that match the imported data.

   .. vale off

   * **Update entity** - Overwrites the existing Campaign or Segment in Mautic with the imported data. An existing Segment keeps its own filters and stays active or inactive as before. Use this option to update configuration, but note that it can overwrite or destroy existing changes on your instance.
   * **Create new entity** - Forces Mautic to create a brand-new Campaign or Segment, even if a matching one already exists. This is the safer option to prevent data loss, but it can lead to duplicate resources.

   .. vale on

#. Click the **Proceed** button.

   |

   .. image:: images/select_actions_import_campaigns.png
      :alt: Highlight of Actions dropdown menu and Proceed buttons in Mautic Import Campaigns 

   |

Once the import is successful, you should see a success notification.

.. image:: images/campaign_import_successful.png
   :alt: Campaign import successful notification

.. important::

   The Mautic instance only supports importing ZIP files. You can use both the command line and API endpoints to import correctly structured JSON files.

.. vale off

Activating an imported Campaign
-------------------------------

.. vale on

Before you activate an imported Campaign, review the following items:

* Open each Campaign event that uses a Stage, another Campaign, Focus Item, Marketing Message, Text Message, Web Notification, Mobile Notification, Contact owner, or User recipient, and select the correct item.
* Open the actions of each imported Form that sends an Email to a User or downloads the latest Asset from a Category, and select the correct User or Category.
* Review the filters of any imported Segment that the import deactivated, and activate the Segment again.
* If the import gave a Custom Field a new alias, review the filters of the imported Segments that use it, including active Segments, and select the new Custom Field.
* If the import gave a Custom Field a new alias, open the imported Form Fields that map to the original alias. Under the **Mapped Field** tab, select the new Custom Field in the **Matching field** dropdown menu.

For details on what the import changes, see :ref:`How Campaign import works`.

Follow the steps below to activate an imported Campaign:
      
#. Click on the **Campaigns** menu.
#. Locate the newly imported Campaign.
#. Click the red toggle button next to the Campaign's name to change the status to active.

   |

   .. image:: images/campaign_inactive_toggle_button.png
      :alt: Highlight of a Campaign's inactive toggle button

   |

#. Click **Yes** when a prompt message appears.

   |

   .. vale off

   .. image:: images/campaign_activation_prompt_message.png
      :alt: A prompt message with text: All scheduled events will execute according to the Reactivation Behaviour setting. Currently set to: Count delay regardless of activation state.

   .. vale on

   |

   .. warning::

      Activating a Campaign doesn't run its events right away. Mautic runs scheduled events the next time the ``mautic:campaigns:trigger`` Cron job runs, and decisions run as soon as a Contact takes the matching action. For more information, see :ref:`Campaign Cron jobs`. Review all Campaign steps, configurations, and associated Assets thoroughly before turning on a Campaign to prevent unintended execution of events.

   .. note::

      Each Campaign has a **Campaign Reactivation Behaviour** setting. It controls how scheduled events with relative delays run when you reactivate the Campaign after deactivating it. You can choose one of these options:

      .. vale off

      * **Use global setting** - Default option. Applies the option selected in the global Campaign settings. This option is available only in an individual Campaign, not in the global settings.
      * **Restart on reactivation** - Resets the delay timer completely. The delay period starts over from zero the moment you reactivate the Campaign.
      * **Count delay only while active** - Pauses the delay timer while the Campaign is inactive. The timer resumes from where it paused once you reactivate the Campaign.
      * **Count delay regardless of activation state** - Keeps the delay timer running continuously in the background, even while the Campaign remains inactive. This is the global default.

      .. vale on

#. The toggle button automatically changes to green, indicating that the Campaign is active.
      
   |

   .. image:: images/campaign_active_toggle_button.png
      :alt: Highlight of a Campaign's active toggle button 

   |

2.\ Using the command line
==========================

You can import Campaigns using the command line:

.. code-block:: bash

   bin/console mautic:entity:import \
   --entity=campaign \
   --file=/tmp/entity_data.zip \
   --user=<user_id>

**Command parameters**

* ``--entity=campaign``: specifies the type of entity to import, in this case, ``campaign``.

* ``--file=/tmp/entity_data.zip``: the path to the ZIP file containing the Campaign data.

* ``--user=<user_id>``: the ID of the User performing the import.

.. important::

   * Ensure the ZIP file is a valid Mautic Campaign export
   * The specified User must have appropriate import permissions
   * Verify the path is correct before running the command

3.\ Using Mautic API
====================

You can import Campaigns programmatically using the Mautic API.

#. **cURL example with ZIP file**

   .. code-block:: bash

      curl -X POST 'https://example.com/api/campaigns/import' \
      -H 'Authorization: Bearer YOUR_ACCESS_TOKEN' \
      -H 'Content-Type: multipart/form-data' \
      -F 'file=@/path/to/campaign_export.zip'

#. **Python example with JSON data**

   .. code-block:: python

      import requests
      import json

      # API Endpoint
      url = 'https://example.com/api/campaigns/import'

      # Authentication
      headers = {
          'Authorization': 'Bearer YOUR_ACCESS_TOKEN',
          'Content-Type': 'application/json'
      }

      # Body must be the full campaign export structure (same as entity_data.json)
      with open('entity_data.json') as f:
          payload = json.load(f)
      }

      # Send import request
      response = requests.post(url, headers=headers, json=payload)

      # Handle response
      if response.status_code == 201:
          print("Campaign imported successfully")

API import methods
------------------

Mautic supports two primary methods of API-based Campaign import:

.. vale off

#. **ZIP file import**
   
   * Use ``multipart/form-data`` content type
   * Upload the complete Campaign export ZIP file
   * Includes all Campaign Assets and dependencies from the ZIP file

#. **JSON data import**
   
   * Use ``application/json`` content type
   * Send Campaign details directly in the request body
   * Useful for creating new Campaigns or updating existing Campaigns

.. vale on

.. important::
    
   * Replace ``example.com`` with your actual Mautic instance domain.
   * Ensure you have a valid access token by accessing the API Credentials section within Mautic's settings.
   * The imported Campaign must comply with Mautic's Campaign structure.
   * Verify import permissions and data integrity.

.. vale off

How Campaign import works
*************************

.. vale on

During the import process, Mautic performs a comprehensive analysis of the data:

.. vale Mautic.FeatureList = NO

* **Permissions:** verifies that the logged-in User has the correct permissions to import.
* **Entities:** identifies required entities for the Campaign to function.
* **Plugin validation:** the import function verifies Plugin installation. It evaluates if a Campaign template depends on an external Plugin. If a required Plugin is missing, the import process halts and prompts the User to install the necessary Plugin before continuing.
* **Conflict resolution:** validates for potential ID conflicts in imported entities. Where conflicts exist, Mautic provides options to:
    
  * Update existing entities, allowing Administrators to update existing Campaigns.
  * Create new entities using a new ID.

* **Automatic data mapping:** the system maps imported data to the correct locations and automatically creates any necessary dependent entities. Campaign events point to the imported Assets, Dynamic Content, Emails, Forms, Landing Pages, Point Groups, and Segments, not to the IDs from the source instance.
* **Custom Fields:** the import creates the Custom Fields that the Campaign uses and that don't exist on your instance yet. It matches Custom Fields by their unique identifier, and updates a Custom Field that already has the same identifier. If another Custom Field already uses the same alias, the import gives the new Custom Field a unique alias and updates the Campaign events to use it. To find the new alias, go to **Settings > Custom Fields** and read the **Alias** column. The import doesn't update Segment filters or Form Fields to use the new alias. They keep using the existing Custom Field with that alias. If a Custom Field also has the same label, the import adds the new alias to the label in parentheses, so that you can tell them apart in lists. When the import updates a Custom Field, it sets the alias from the ZIP file, even if another Custom Field already uses it. Both Custom Fields then read and write the same Contact values. This happens when you import a file again after the first import gave one of its Custom Fields a new alias. Before you import a file again, make sure that none of its Custom Fields got a new alias.
* **Tags:** the import creates the Tags that the Campaign's events use and that don't exist yet.
* **Items not included in the export:** the import looks for the Stages, other Campaigns, Focus Items, Marketing Messages, Text Messages, Web Notifications, and Mobile Notifications that the Campaign's events use on your instance. It matches each item by the unique identifier that Mautic gives it when it's created. An item that someone created by hand on your instance doesn't match, even if it has the same name. If no item with the same identifier exists, the import clears that selection in the event.
* **Companies:** the import looks for the Companies that the Campaign's events use by name, and creates the ones that don't exist yet.
* **Form actions:** the import updates the actions of the imported Forms to use the imported Assets, Emails, Point Groups, and Segments, and creates the Tags they use. It looks for the Categories that **Download an Asset** actions use by their unique identifier, and clears the selection if the Category doesn't exist.
* **Users:** the import clears the Contact owner selections in Campaign events and the User recipients in **Send Email to User** events and Form actions, because Mautic can't match Users across instances.
* **Segment filters:** the import updates the filters of the imported Segments to use the matching items on your instance. If the import can't find an item that a filter selects, it removes that item from the filter and deactivates the Segment, so that Mautic doesn't build the Segment with different rules than on the source instance. This also applies when a filter selects several items and only some of them are missing, and to every filter on **Owner**, because Mautic can't match Users across instances. Review the filters before you activate the Segment again.
* **Form aliases:** the import stops with an error if the alias of a Form or Form Field in the ZIP file isn't valid. Aliases can only use lowercase letters, numbers, and underscores, up to 64 characters. A Form Field alias also can't be only a number or a word that the database reserves. The import screen doesn't name the alias, and only shows the message 'Please select a valid campaign import file' instead. If the ZIP file contains one Campaign, the import saves nothing. Correct the alias in the file and import it again. If the ZIP file contains several Campaigns, the Campaigns before the one with the invalid alias stay imported. Before you import the corrected file, delete these Campaigns and the Forms, Custom Fields, and Segments that the import created for them. Don't import the file again over the saved items with **Update entity**. If the import gave a Custom Field a new alias, the update sets the original alias again, so two Custom Fields have the same alias. **Create new entity** doesn't fix the saved items either. It imports another copy and leaves the saved items in place, and it can update an existing Segment instead of creating a new one.
* **Form results tables:** the import creates a results table for each imported Form, named ``form_results_{ID}_{alias}``. The database limits this name to 64 characters, so a valid Form alias can still be too long for it. The import then stops with an error. By then, it has saved the Campaign, the Form, and the Custom Fields and Segments that come before the Form in the file. The Campaign has no events or Contact sources, and the Form has no Form Fields. Instead of the import results, Mautic shows an 'Internal Server Error' message. The saved Segments are active, and their filters still use the IDs from the source instance. For example, a Segment membership filter can select a different Segment on your instance. If you keep a saved Segment, open its filters and select the correct items. To recover, shorten the Form alias in the file to 30 characters or fewer. Then delete the Campaign, the Form, and the Custom Fields and Segments that the failed import created, and import the corrected file. Don't import the file again over the saved items with **Update entity**. If the import gave a Custom Field a new alias, the update sets the original alias again, so two Custom Fields have the same alias. **Create new entity** doesn't fix the saved items either. It imports another copy and leaves the saved items in place, and it can update an existing Segment instead of creating a new one.
* **Campaign activation:** after a successful import, the Campaign remains inactive by default.

.. vale Mautic.FeatureList = YES
