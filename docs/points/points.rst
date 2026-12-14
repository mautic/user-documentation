
Points
######

Points provide a way for properly weighing Contacts. These Points have both triggers and actions. The following section outlines all the relevant term definitions, and a thorough understanding of how Points function. This helps make your overall marketing automation process successful using Points

.. vale off

Point Actions
*************

.. vale on

Point Actions are those times when a Contact receives a change in their Point total. These actions can be either positive or negative Point changes and occur based on a particular action as you determine.

To add a new action:

1. On the left side, navigate to **Points > Manage Actions** and click the **New** button located in the top right corner to open the **New Point Action** window.

.. image:: images/new_points_action.png
    :alt: Screenshot of New Points action

2. In the main panel, fill in the following fields:

   * **Name** - The name of your action. This is how the action displays in your list of actions, so choose an identifiable name.

   * **Description** - Add a description to help you find certain actions. There may be more actions which are similar or more in-depth.

   * **Change Points (+/-)** - The value change to set for the action. The ``+`` isn't necessary when adding Points. When subtracting Points, add the ``-`` symbol.

   * **Action taken by Contact** - This is the behavior or action the Contact must complete to trigger the action.

   * **Point Group** - Identify the target group for the action. If you leave this empty, the action applies to the Contact's overall Point total instead of a specific group.

3. On the right side is more information:

   * **Category** - Organize your Point Actions based on their goals, Campaigns, etc. For more information, see :doc:`Categories</categories/categories-overview>`. All Points accumulate on a Contact record, regardless of Category. There is one Points score for each Contact.

   * **Active and Activate/Deactivate at date/time** - Once you have a Point action, Mautic awards Points when a Contact completes the action. Points aren't given for inactive actions. If you have target behaviors that you want to award Points for within a certain time period, you can set the activate and deactivate dates

   * **Is repeatable** - To award Points each time a Contact completes an action, set the toggle to **Allow multiple scores**. To award Points **only** the first time someone completes the action, leave it set to **One-time scoring only** - this is the default.

4. Click **Save** or **Save & Close**.

Visits specific URL
===================

The **Visits specific URL** action awards Points when a Contact visits a tracked URL that matches an address you specify. When you choose this action from **Action taken by Contact**, Mautic displays these fields:

.. vale off

* **Page URL** - The address to track. Plain text matches anywhere in the visited URL, and Mautic ignores ``http://`` or ``https://``. For example, ``product/123`` matches ``https://example.com/product/1234``. Wildcard patterns such as ``*product/123*`` also work.

* **Total time spent** - Awards Points once the Contact has spent at least this much time on the matching URL across all their visits.

* **Page hits** - Awards Points once the Contact has visited the matching URL at least this many times.

* **First visit only** - Awards Points only on the Contact's first visit to the matching URL.

* **Returns within** and **Returns after** - Award Points when the Contact returns to the matching URL within, or after, the time period you set.

Mautic evaluates the action on every tracked hit, including visits to Landing Pages, and awards Points only when the Contact meets every condition you set.

**Total time spent** and **Page hits** count activity on the matching URL across all the Contact's visits. Mautic measures time spent with the tracking script, so a visit's time counts only after the Contact loads another tracked URL. That next hit can be on any tracked URL, so the Contact doesn't need to return to the matching URL. When Mautic evaluates these thresholds depends on which ones you set:

* **Total time spent** only - on the hit that follows a visit to the matching URL.
* **Page hits** only - on a visit to the matching URL.
* Both - on the hit that follows a visit to the matching URL. Mautic also evaluates a visit to the matching URL when the Contact's previous hit wasn't on the matching URL, but only if that visit is the one that brings the Contact to the **Page hits** threshold. The Contact must meet both thresholds on the same hit.

These totals include only hits whose URL contains the **Page URL** as you enter it, including any ``http://`` or ``https://``. For example, if **Page URL** is ``https://example.com/product``, a visit to ``http://example.com/product`` matches the action but doesn't add to either total. To count visits over both ``http://`` and ``https://``, leave the scheme out of **Page URL**.

**First visit only**, **Returns within**, and **Returns after** describe the current visit, so the Contact meets them only when the current hit matches the **Page URL**. If you combine them with **Total time spent**, Mautic evaluates the total time only on a visit to the matching URL.

.. vale on

.. vale off

Filter Point Actions with Quick filters
=======================================

.. vale on

Use **Quick filters** on the Point Actions list to find actions by how they change a Contact's Points, or to find the actions that can run more than once.

#. Go to **Points** > **Manage Actions**.

#. Next to the search box, click the **Quick filters** button.

   .. image:: images/points-actions-quick-filters-button.png
      :align: center
      :alt: Point Actions list with the Quick filters funnel icon highlighted next to the search box

#. Select one or more filters:

   * **Point gain** under **Point change** - shows actions that add Points, and adds the ``type:gain`` command to the search box.

   * **Point loss** under **Point change** - shows actions that deduct Points, and adds the ``type:loss`` command to the search box.

   * **Repeatable** under **Others** - shows actions with **Is repeatable** set to **Allow multiple scores**, and adds the ``is:repeatable`` command to the search box.

   You can't select **Point gain** and **Point loss** together. Actions set to change Points by ``0`` don't match either option.

   .. image:: images/points-actions-quick-filters-options.png
      :align: center
      :alt: Quick filters popover with Point gain and Repeatable selected, and the Apply selected button highlighted

#. Click **Apply selected**.

   The list shows only the matching actions, and the search box shows the commands for the selected filters.

   .. image:: images/points-actions-quick-filters-applied.png
      :align: center
      :alt: Point Actions list filtered to repeatable actions that add Points, with type:gain is:repeatable in the search box

You can also type these commands in the search box. To find one-time actions, search for ``!is:repeatable``. For the full list of search commands and operators, see :doc:`Searching Mautic </search/search_operators>`.

.. vale off

Point Triggers
**************

.. vale on

Once a Contact has accumulated a Point total, you may want to trigger an action with the Contact. You may create multiple triggers for different Point values.

To add a new trigger, on the left side, navigate to **Points > Manage Triggers** and click the **New** button located in the top right corner to create a new Point Trigger.

.. image:: images/new_points_trigger.png
    :alt: Screenshot of New Points trigger

Creating Point Triggers is like creating Point Actions. The **Name**, **Description**, **Category**, and **Active** options are all the same. Point Triggers also include the following options:

* **Minimum number of Points** - The minimum number of Points a Contact must reach for this Point Trigger to fire.
* **Contact color** - This sets a highlight color for Contacts who earn at least the minimum number of Points.
* **Trigger for existing applicable Contacts upon saving** - Select 'Yes' to apply this trigger to Contacts who already have the minimum number of Points.

Once you have decided and entered those options, go to the **Events** tab. Here, you can trigger one or more events once a Contact has reached your predetermined Point total. These Point Triggers and associated events are also fully customizable.

.. image:: images/new_points_trigger_events.png
    :alt: Screenshot of New Points trigger events

.. warning::

   Deleting a Point Trigger permanently deletes its event configuration and trigger history. You can't undo this action.

Campaign triggers
=================

**Modify Contact's Campaigns** - Add a Contact to or remove a Contact from any Campaigns you have activated.

.. image:: images/modify_contacts_campaigns.png
    :alt: Screenshot of Modify Contact's Campaigns

Contact triggers
================

**Modify Contact's Segments** - Add a Contact to or remove a Contact from any Segments you have activated.

.. image:: images/modify_contacts_segments.png
    :alt: Screenshot of Modify Contact's Segments

**Modify Contact's tags** - Add or remove any Tags on the Contact record. If a Tag doesn't exist, you may create a new one in the edit window for this event.

.. image:: images/modify_contacts_tags.png
    :alt: Screenshot of Modify Contact's Tags

.. vale off

**Change contact's stage** - Move the Contact to a Stage you select when the trigger fires. Choose an activated Stage to move the Contact into, or choose **Remove existing stage** to clear the Contact's current Stage. When moving between Stages, a Contact can only move forward. Mautic won't move a Contact to a Stage with a lower weight than their current Stage. If the Contact is already in the selected Stage, nothing changes. When Mautic changes or removes a Stage, it records a 'Stage changed' entry on the Contact's timeline. For more information on Stages and weights, see :ref:`moving contacts between stages`.

.. vale on

Add-on triggers
===============

**Push Contact to Integration** - To only push Contacts to an Integration after hitting a minimum Point total, use this option. You must have the **Triggered action push Contacts to Integration** option selected in the Integration. After selecting this event, the system displays a dialog box where you can choose which Integration to push the Contact to. For example, if you base your definition of a Marketing Qualified Lead (MQL) on Point values, you may decide to only push Contacts who are MQLs to your CRM. Once a Contact meets the Points requirement to be an MQL, use this action to push the Contact to your CRM.

.. image:: images/push_contact_to_integration.png
    :alt: Screenshot of Push Contact to Integration

.. note:: 

    The Push Contact to Integration action isn't supported with the Salesforce Plugin.

Email triggers
==============

**Send an Email** - Send a template Email to the Contact based on their engagement. This may be some sort of special offer, congratulations, etc.

.. image:: images/send_an_email.png
    :alt: Screenshot of Send an Email trigger

**Send an Email to User** - Tell a team member that a Contact has reached a minimum number of Points. There is an option in this event to send the Email to the Contact's owner. You may either write a basic Email in the editor, or use a template Email.
  * Selecting a User and selecting the option of **send Email to Contact's owner** notifies both Contacts.

  * If User has no owner or if the owner is same as the Mautic User, this sends only one Email.

  * You can add more Emails to 'to', 'cc' and 'bcc' fields - separated by a comma. You can add space after each comma if needed.

  * Sends Notification to all address - User's Email, owner's Email, to, cc and bcc.

.. image:: images/send_an_email_to_user.png
    :alt: Screenshot of Send an Email to User Email trigger