.. vale off

Projects
########

.. vale on

Projects give you one place to group everything that belongs to a single marketing initiative. Instead of hunting for the Campaigns, Emails, Segments, and other entities behind a launch, you assign them all to a Project and manage them together. A Project works like a folder that spans entity types, so you can see how the pieces of an initiative fit together and find related entities quickly.

You can assign many entity types to a Project, including:

.. vale off

* :doc:`Assets </components/assets>`
* :doc:`Campaigns </campaigns/campaigns_overview>`
* :doc:`Companies </companies/companies_overview>`
* :doc:`Dynamic Web Content </components/dynamic_web_content>`
* :doc:`Emails </channels/emails>`
* :doc:`Focus Items </channels/focus_items>`
* :doc:`Forms </components/forms>`
* :doc:`Landing Pages </components/landing_pages>`
* :doc:`Marketing Messages </channels/marketing_messages>`
* :doc:`Points </points/points>`
* :doc:`Segments </segments/manage_segments>`
* :doc:`Stages </stages/stages>`
* :doc:`Text messages </channels/sms>`

.. vale on

.. vale off

Managing Projects
*****************

.. vale on

To open the Projects list, select Projects in the left main menu. From here, you can create a new Project, open an existing one, and delete Projects you no longer need. The list shows each Project along with the number of entities assigned to it.

.. image:: images/projects_list_view.png
   :align: center
   :alt: Projects list showing the New button and the Projects entry in the left menu

|

.. vale off

Creating Projects
=================

.. vale on

To create a Project:

#. Select **New**.
#. Give it a name and an optional description.

.. image:: images/create_new_project_form.png
   :align: center
   :alt: Create new Project screen with Name and Description fields

|

Each Project name must be unique. If you enter a name that's already in use, Mautic displays 'A project with this name already exists.' and asks you to choose another.

.. vale off

Editing Projects
================

.. vale on

You can edit a Project's name and description at any time. There are two ways to do this.

#. **From the Projects list:**

   #. Click the three-dots icon next to the Project you want to edit.
   #. Click **Edit** to open the Edit Project screen.
   #. Edit the Project and click **Save** or **Save & Close** to save it.

   .. image:: images/edit_project_from_dashboard.png
      :align: center
      :alt: Projects list with the Options menu open and the Edit action highlighted

   |

#. **From the Project's detail view:**

   #. Click the Project name to open its detail view.
   #. Click **Edit** at the top to open the Edit Project screen.
   #. Edit the Project and click **Save** or **Save & Close** to save it.

   .. image:: images/edit_project_from_detail.png
      :align: center
      :alt: Project detail view with the Edit button highlighted at the top

   |

.. vale off

Deleting Projects
=================

.. vale on

There are two ways to delete Projects.

#. **To delete one or more Projects at once:**

   #. Select the checkbox of the Projects you want to delete. Selecting a checkbox automatically opens a blue banner on top of the table.
   #. Click **Delete selected**.
   #. Confirm the deletion.

   .. image:: images/delete_selected_projects.png
      :align: center
      :alt: Projects list with two Projects selected and the Delete selected banner

   |

#. **To delete a single Project:**

   #. Click the three-dots icon next to the Project you want to delete.
   #. Select **Delete**.
   #. Confirm the deletion.

   .. image:: images/delete_single_project.png
      :align: center
      :alt: Projects list with the Options menu open and the Delete action highlighted

   |

Deleting a Project removes the references to it from every assigned entity, but it doesn't delete the entities themselves.

.. vale off

Assigning entities to a Project
===============================

.. vale on

There are two ways to assign entities to a Project.

#. **From the entity** - When you create or edit a supported entity, such as an Email or a Campaign, use the Projects field to assign it to one or more Projects. If you have permission to create Projects, you can also type a new name in this field and select **Hit enter to create** to make a new Project on the spot.

   |

   .. image:: images/assign_project_from_email.png
      :align: center
      :alt: Email edit view with the Projects field used to assign the Email to a Project

   |

#. **From the Project**:

   #. Open a Project and select the button for adding entities. Its label depends on the entity types you can edit:

      * If you can edit only one entity type, the button names that type, for example **Add new to project Email**. Selecting it opens the picker for that entity type directly.
      * Otherwise, the button reads **Add Entities to Project**.

      |

      .. image:: images/add_entities_to_project_button.png
         :align: center
         :alt: Project detail view highlighting the Add Entities to Project button

      |

   #. If the button reads **Add Entities to Project**, choose the entity type you want to add, such as Email, Form, or Campaign.
   #. Select the specific entity of that type to add to the Project.

.. vale off

Deleting entities from Projects
===============================

.. vale on

To delete an entity from a Project:

#. Click the three-dots icon next to the entity you want to remove.
#. Click the **Remove from project** button.
#. Confirm the removal.

.. image:: images/remove_item_from_project.png
   :align: center
   :alt: Options menu on a Project entity showing the Remove from project action

|

.. vale off

Finding entities by Project
===========================

.. vale on

To see entities assigned to a Project, go to the Project dashboard. From the Projects list, select the Project's name or the entities label in the **# Entities** column. Both open the Project's detail view, where Mautic lists every assigned entity grouped by type. From here, you can also remove entities or add new ones.

If you have many Projects, use the search bar at the top of the Projects list to find one quickly:

#. Type the Project's name.
#. Press **Enter**.
#. Select the Project's name or its entities label to open it.

.. image:: images/search_projects_list.png
   :align: center
   :alt: Projects list with a Project name typed in the search bar and the entities label highlighted

|

.. vale off

Filtering Projects with Quick filters
=====================================

.. vale on

Use **Quick filters** on the Projects list to narrow it to the Projects you own or the Projects that already contain a given entity type, without typing search commands.

#. Go to **Projects**.
#. Next to the search box, click the **Quick filters** button.

   .. image:: images/projects-quick-filters-button.png
      :align: center
      :alt: Projects list with the Quick filters funnel button highlighted next to the search box

   |

#. Select one or more filters in the **Ownership** or **Associated resources** section.
#. Click **Apply selected**.

   .. image:: images/projects-quick-filters-options.png
      :align: center
      :alt: Quick filters popover on the Projects list with the Email and Campaign filters selected and the Apply selected button highlighted

   |

Each filter adds its search command to the search box.

.. vale off

.. list-table::
   :header-rows: 1

   * - Group
     - Quick filter
     - Search command
     - Shows
   * - **Ownership**
     - **My items**
     - ``is:mine``
     - Projects you own
   * - **Associated resources**
     - **With emails**
     - ``has:emails``
     - Projects with at least one Email assigned
   * - **Associated resources**
     - **With campaigns**
     - ``has:campaigns``
     - Projects with at least one Campaign assigned
   * - **Associated resources**
     - **With landing pages**
     - ``has:pages``
     - Projects with at least one Landing Page assigned
   * - **Associated resources**
     - **With assets**
     - ``has:assets``
     - Projects with at least one Asset assigned

.. vale on

When you select more than one filter, the list shows only the Projects that match all of them. For example, selecting both Email and Campaign filters shows the Projects that contain both Emails and Campaigns. You can also type these commands in the search box yourself. Add ``!`` in front of a command to exclude matching Projects, for example ``!has:assets`` shows the Projects without any Assets. To clear the filters, click the **Quick filters** button and click **Reset**.

For more search commands and operators, see :doc:`Searching Mautic </search/search_operators>`.

.. vale off

Permissions
***********

.. vale on

Projects use their own permission set, which you can grant per Role. To configure these permissions:

#. Go to **Settings** > **Roles**
#. Open or create a Role
#. Find the **Project permissions** section.

Alongside the standard **View**, **Edit**, **Create**, **Delete**, and **Full** permissions, there's a separate **Associate with other entities** permission that controls whether a User can attach entities to and detach entities from Projects. A User needs this permission to use the Projects field on an entity or the add and remove actions on a Project.

For more information on creating Roles and configuring their permissions, see :ref:`Roles overview` and :ref:`Setting Role permissions <setting granular permissions>`.
