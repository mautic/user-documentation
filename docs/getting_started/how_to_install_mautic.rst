Installation
############

There are several ways to install Mautic, you should select the most appropriate method for your situation and technical knowledge.

- Installing :ref:`using the production package<Using the production package>`, with either the :ref:`web-based installer<using the web-based installer>` or :ref:`from the command line<Installing with command line>`.

- Installing locally by :ref:`cloning from GitHub<Installing from GitHub>` - for testing and local development,

- :ref:`Installing with Composer`

Using the production package
****************************

You can install the Mautic production package either by uploading the zipped installation package into the server location or using the command-line installation. The Mautic production package also requires access to a database server.

The Mautic installation is a three-step process:

#. Check that the server environment meets Mautic's requirements.
#. Integrate the database server with the Mautic server.
#. Create an administrator account to access the Mautic server.

Preparing for installation
==========================

Before installing a package, ensure that:

* Your server environment meets the minimum requirements for the version you are installing. Read more in :xref:`Mautic's Requirements`.
  
* Your server directory is writable by the Mautic web server.
  
* Your database meets the minimum requirements for the supported databases and valid User permissions to access to the database. Read more in :xref:`Mautic's Requirements`.
  
* Your server has enough free disk space to run the installation. Consider the database size as well.
  
* PHP's ``max_execution_time`` is at least 240 seconds.

Database configuration
~~~~~~~~~~~~~~~~~~~~~~

.. warning::

   This section describes proposed PostgreSQL support in `Mautic core PR #17854 <https://github.com/mautic/mautic/pull/17854>`_. The implementation remains a draft with no confirmed release target. The PostgreSQL features and helpers described here aren't available in released Mautic versions.

PostgreSQL support requires PostgreSQL 16 or later, built with International Components for Unicode (ICU) support, and PHP's ``pdo_pgsql`` extension. Use a UTF8 database. The database User must own the Mautic schema objects and have permission to create functions and an ICU collation. You don't need a custom PostgreSQL server extension.

In the web-based installer, select **PostgreSQL** as the database driver and use port ``5432`` unless your server uses a different port. For command-line installation, set ``--db_driver=pdo_pgsql`` and ``--db_port=5432`` alongside your database and administrator settings. The installer selects the PostgreSQL ``UTF8`` connection character set automatically.

If your hosting provider creates the database for you, use that database's name and credentials. Creating a database through the installer also requires the PostgreSQL account to have ``CREATEDB`` permission.

For an existing PostgreSQL installation, back up your database and schedule a maintenance window before running the normal Mautic migrations. The text collation migration takes table locks and rebuilds affected indexes and text foreign keys. If existing unique values conflict under the new collation, the migration rolls back. Resolve the conflicting Mautic records before retrying.

Text equality and uniqueness use PostgreSQL's ICU collation. Rare Unicode comparisons and trailing-space behavior can differ from MySQL. Mautic translates common regular-expression patterns, but advanced ICU syntax can require changes for PostgreSQL regular expressions. Review custom Segment and Report filters when moving an installation to PostgreSQL. Switching the database driver doesn't transfer data from MySQL or MariaDB.

Downloading a production package
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To get started :xref:`Download Mautic` to access the zip file of the latest stable release. 

For more information about the available Mautic packages, visit the :xref:`Mautic Releases` Landing Page.

Uploading the production package
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

After downloading a desired package, upload the package zip file to your web server, and unzip it in the directory where you plan to host the Mautic instance.

Your web server must have the permissions to access the unzipped files.

Using the web-based installer
=============================

To access the Mautic server from your browser, enter the URL that corresponds to the Mautic instance (for example, `https://m.example.com`) in your web browser. It's recommended to secure your installation with an SSL certificate (https).

Conducting environment checks
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

After loading the package in the server, the Mautic installer validates if it can run successfully in your server environment. 

You must resolve installation errors, displayed in red, before completing the Mautic package installation successfully. Warnings, displayed in orange, are often recommendations for a better Mautic experience.

.. image:: images/mautic-install-pre-flight-check.png
  :width: 600
  :alt: Screenshot showing Mautic pre-flight checks with warning about installing on a non-SSL connection

If the environment checks are successful - displayed in green - click **Next Step** to begin the installation process.

Integrating the database
~~~~~~~~~~~~~~~~~~~~~~~~

Mautic assumes that the database is on the same server as Mautic.  

For setting the database server on the **Mautic Installation-Database Setup** window:

* Select **Database Driver**.
  
* Enter **Database Host**.
  
* Enter **Database Name**.
  
* Enter **Database Username**.
  
* If desired, you can also enter values for **Database Port**, **Database Table Prefix**, **Database Password**, and **Prefix for backup tables**.
  
* **Backup existing tables?** is on by default, but you should turn it off for a new installation.

.. image:: images/mautic-database-configuration.png
  :width: 600
  :alt: Screenshot of database configuration screen

Click **Next Step**.

Creating the administrator account
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To create an Administrator account for your Mautic instance, enter values for the different fields on the **Mautic Installation - Administrative User** window. 

.. image:: images/mautic-create-admin-user.png
  :width: 600
  :alt: Screenshot showing the create User screen

Click **Next Step**. Mautic finishes the installation and displays the **Mautic Installation - Final Steps** window. Click **Proceed to Mautic** to open the login screen.

Logging into Mautic
~~~~~~~~~~~~~~~~~~~

On the Mautic login screen, enter the administrator credentials you set during installation.

.. image:: images/mautic-login-screen.png
  :width: 600
  :alt: Mautic login screen with fields for your credentials and the Login button

Click **Login** to continue working on your Mautic instance.

After installation, configure your Email transport in **Settings** > **Configuration** > **Email Settings**. See :ref:`Email settings`.

Installing with command line
============================

You can also install Mautic using the command line. You can either pass the settings parameters in the command, or create a local PHP file with your database settings. You can also define properties in this file using the syntax expected by the command-line options. Note that Mautic requires a complex password from version 5.1.

Use the command ``path/to/php bin/console mautic:install --help`` for the list of options and flags available.

.. code-block:: text

  Arguments:
    site_url                                 Site URL.
    step                                     Install process start index. 0 for requirements check, 1 for database, 2 for admin, 3 for configuration, 4 for final step. Each successful step will trigger the next until completion. [default: "0"]

  Options:
    -f, --force                              Do not ask confirmation if recommendations triggered.
        --db_driver=DB_DRIVER                Database driver.
        --db_host=DB_HOST                    Database host.
        --db_port=DB_PORT                    Database port.
        --db_name=DB_NAME                    Database name.
        --db_user=DB_USER                    Database user.
        --db_password=DB_PASSWORD            Database password.
        --db_table_prefix=DB_TABLE_PREFIX    Database tables prefix.
        --db_backup_tables=DB_BACKUP_TABLES  Backup database tables if they exist; otherwise drop them. (true|false)
        --db_backup_prefix=DB_BACKUP_PREFIX  Database backup tables prefix.
        --admin_firstname=ADMIN_FIRSTNAME    Admin first name.
        --admin_lastname=ADMIN_LASTNAME      Admin last name.
        --admin_username=ADMIN_USERNAME      Admin username.
        --admin_email=ADMIN_EMAIL            Admin email.
        --admin_password=ADMIN_PASSWORD      Admin user.

The ``step`` argument sets the step the installation starts from. After each step succeeds, the command continues with the next one until the installation completes:

* ``0`` checks the installation requirements. This is the default.
* ``1`` creates the database, its schema, and the default data.
* ``2`` creates the administrator User.
* ``3`` runs the final steps. It saves the site URL to the configuration and records the database migrations as applied.

Any other value, including the ``4`` the help text lists, starts at step ``0``.

If step ``0`` finds missing optional settings, such as a low PHP ``memory_limit``, the command lists them and asks 'Continue with install anyway? [yes/no]'. Enter ``yes`` to continue the installation. To skip the question, add ``--force`` to the command. Without ``--force``, a run that can't ask the question, such as one with ``--no-interaction``, stops without installing Mautic.

.. warning::

   Unless you add ``--db_backup_tables=true`` to the command, the installation deletes existing Mautic tables without a backup. This covers any table in the database with the same name as a table Mautic creates. The command ignores ``db_backup_tables`` in ``local.php``, so setting it to ``true`` there doesn't keep your tables. With ``--db_backup_tables=true``, the installation keeps those tables by renaming them with the backup prefix, ``bak_`` by default. Before it renames them, it deletes any existing tables that already use those backup names, such as ``bak_`` tables from an earlier installation. As a result, running the installation again with this option replaces the previous backup. If you need an earlier backup, copy its tables to another database before you run the installation again.

Use the syntax below within a ``local.php`` file:

.. code-block:: php

  <?php
  // Example local.php to test install (to adapt of course)
  $parameters = array(
    // Do not set db_driver and site_url as they are used to assume Mautic is installed
    'db_host' => 'localhost',
    'db_table_prefix' => null,
    'db_port' => 3306,
    'db_name' => 'mautic',
    'db_user' => 'mautic',
    'db_password' => 'mautic',
    'db_backup_prefix' => 'bak_',
    'admin_email' => 'admin@example.com',
    'admin_password' => '{admin password}',
  );

Replace ``{admin password}`` with a unique, complex password, both in this file and in the command in the next section. The installation keeps the entries from this file in ``local.php``, so the password stays there in plain text. After the installation completes, remove the ``admin_password`` line from ``local.php``.

Installing with a local PHP file
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ 

Run the following command after replacing the path to PHP bin and Mautic instance URL. 

``path/to/php bin/console mautic:install https://m.example.com``

If desired, you can also add parameters in the install command:

.. code-block:: shell

  path/to/php bin/console mautic:install https://m.example.com \
    --db_driver="pdo_mysql" --db_host="db" --db_port="3306" --db_name="db" --db_user="db" --db_password="db" \
    --db_backup_tables="false" --admin_email="admin@mautic.local" --admin_password="{admin password}"

As the installation process begins, it flags up warnings and aborts if there are any critical errors.

.. code-block:: shell

  Mautic Install
  ==============

  Parsing options and arguments...
  0 - Checking installation requirements...
  Missing optional settings:
    - [0] The memory_limit setting in your PHP configuration is lower than the suggested minimum limit of 512M. Mautic can have performance issues with large datasets without sufficient memory.
  Continue with install anyway? [yes/no]yes
  Ready to Install!
  1 - Creating database...
  1.1 - Creating schema...
  1.2 - Loading fixtures...
  2 - Creating admin user...
  3 - Final steps...

  ================
  Install complete
  ================

You can now log in to your Mautic instance with your Mautic Admin credentials. Then configure your Email transport - see :ref:`Email settings`.

Installing from GitHub
**********************

It's essential to have all the files locally - including automated tests - from the GitHub repository when testing Mautic or contributing to it. Many of these files aren't included in the production build process.

Cloning Mautic from GitHub
==========================

1. Install the :xref:`GitHub CLI` tool.

2. Click **Fork** at the top-right corner of the Mautic GitHub repository to make a personal fork. You can also click to go directly to your fork if you already have one, if you don't then GitHub offers to create one.

3. After the fork is complete, click the green **Code** button to access the command for cloning the repository.

4. Switch to your terminal, and when in the directory where you wish to install Mautic, paste the command using the :xref:`GitHub CLI` tool this is in the format:

.. code-block:: shell
  
  gh repo clone username/mautic

.. note:: 

  Please always choose to fork into a **personal account** rather than an organization. The latter prevents Mautic's maintainers from working with your Pull Request.

Install Mautic using DDEV
==========================

You can use :xref:`DDEV` which Mautic recommends for testing and development. To get started:

#.  Install :xref:`DDEV`.

#.  Install and ensure you have :xref:`Docker` running on your system.

#.  You can now change into the Mautic directory and kick off the DDEV quickstart using the command:
   
.. code-block:: shell
  
    ddev start

.. note:: 

  For troubleshooting see :xref:`DDEV Troubleshooting`.

  See Mautic's :xref:`Handbook` for more detailed instructions.

.. vale off

This spins up a DDEV instance (which includes Mailhog, PHPMyAdmin, and Redis Commander) - by default at ``https://mautic.ddev.site`` - and also gives the option to set up Mautic ready for you to use.
.. vale on

This runs through the Composer install process, and installs Mautic at the command line with a default username of ``admin`` and password of ``Maut1cR0cks!`` (note: pre Mautic 5.1 the password is just `mautic`.

Installing with Composer
************************

Since :xref:`Mautic 4` it's possible to install and manage Mautic using the full power of Composer. Mautic uses the latest version of :xref:`Composer`.

Mautic is in the process of decoupling Plugins and Themes from core, however at present while they have been technically mirrored out into separate repositories, the source files remain in the main :xref:`Mautic GitHub repository`.

When you clone from GitHub, running ``composer install`` installs all the dependencies, there are some other handy features which you can take advantage of when installing and managing Mautic.

.. vale off

Using the Recommended Project
=============================

.. vale on

The Mautic :xref:`Recommended Project` is a template which provides a starter kit for managing your Mautic dependencies with Composer.

.. note::
  The instructions below refer to the global Composer installation. You might need to replace Composer with ``php composer.phar`` or something similar for your setup.

The basic command to use the Recommended Project is:

.. code-block:: shell

  composer create-project mautic/recommended-project:^7 some-dir --no-interaction

With Composer you can add new dependencies to install along with Mautic:

.. code-block:: shell

  cd your-directory
  composer require mautic/mautic/helloworld-bundle

.. note::

  As this method of installation moves the core app files into a folder called ``docroot`` from which Mautic runs, you should ensure that you configure your web server to serve files from this directory. This might mean updating your virtual host and/or NGINX configuration to have ``<your directory>/docroot`` as the root directory. If you don't do this, it's likely you'll see errors when you try to access your Mautic instance.

The Composer ``create-project`` command passes ownership of all files to the created project. You should create a new git repository, and commit all files not excluded by the .gitignore file.

.. vale off

What does the Recommended Project template actually do?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. vale on

When installing the given ``composer.json`` the following occurs:

- Install Mautic in the ``docroot`` directory. See earlier note about updating your hosting configuration.
- Autoloader uses the generated Composer autoloader in ``vendor/autoload.php``, instead of the one provided by Mautic in ``docroot/vendor/autoload.php``.
- Plugins - packages of type ``mautic-plugin`` - are in ``docroot/plugins/``.
- Themes - packages of type ``mautic-theme`` - are in ``docroot/themes/``.
- Creates ``docroot/media`` directory.
- Creates environment variables based on your ``.env`` file. See ``.env.example``.

.. vale off

Composer FAQs
=============

.. vale on 

Should you commit downloaded third party Plugins?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Composer says that the :xref:`Composer commit dependencies`. They provide arguments against but also workarounds if a project decides to do it anyway.

Should you commit the scaffolding files?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The :xref:`Mautic Composer scaffold` Plugin can download the scaffold files - for example ``index.php``, ``.htaccess`` - to the ``docroot/`` directory of your project.


If you haven't customized those files you could choose to not commit them in your version control system - for example, git. If that's the case for your project it might be convenient to automatically run the Mautic Scaffold Plugin after every install or update of your project.

.. vale off

You can achieve that by registering ``@composer mautic:scaffold`` as post-install and post-update command in your composer.json:

.. vale on

.. code-block:: json

  "scripts": {
      "post-install-cmd": [
          "@composer mautic:scaffold",
          "..."
      ],
      "post-update-cmd": [
          "@composer mautic:scaffold",
          "..."
      ]
  },

How can you apply patches to downloaded Plugins?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

If you need to apply patches - depending on the Plugin, a pull request is often a better solution - you can do so with the ``composer-patches`` Plugin.

To add a patch to Mautic Plugin foobar insert the patches section in the extra section of ``composer.json``:


.. code-block:: json

  "extra": {
      "patches": {
          "mautic/foobar": {
              "Patch description": "URL or local path to patch"
          }
      }
  }

.. vale off

How can you specify a PHP version?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. vale on

Review :xref:`Mautic's Requirements` for the PHP versions your Mautic version supports. A Composer update could upgrade a package to a version that requires a newer PHP release than the one on your server.

To prevent this, specify the PHP version you want to use in the config section of ``composer.json``, as in this example.

.. code-block:: json

  "config": {
      "sort-packages": true,
      "platform": {
          "php": "8.2"
      }
  },


How can you use another folder than ``docroot`` as the root folder?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

By default the ``composer.json`` file places all Mautic core, Plugin and Theme files in the ``docroot`` folder.
It's possible to change this folder to your own needs.

In following examples, ``docroot`` moves into ``public``.

.. note::

  Remember that you must also update your web server configuration to point to the new folder.

New installations
-----------------

* Run the create-project command without installing:

.. code-block:: bash
  
  composer create-project mautic/recommended-project:^7 some-dir --no-interaction --no-install

* Do a find and replace in the ``composer.json`` file to change ``docroot/`` into ``public/``
* Review the changes in the ``composer.json`` file to ensure that there are no unintentional replacements
* Run ``composer install`` to install all dependencies in the correct location

Existing installations
----------------------

* Move the ``docroot/`` to ``public/``

.. code-block:: bash

  mv docroot public

* Do a find and replace in the ``composer.json`` file to change ``docroot/`` to ``public/``
* Review the changes in the ``composer.json`` file to ensure that there are no unintentional replacements
* Run ``composer update --lock`` to ensure the autoloader is aware of the changed folder

.. vale off

Setting up a local testing environment with DDEV
************************************************

.. vale on

Often there is a need to have a local environment for testing Mautic - for example making a backup, testing new features or bug fixes.

In Mautic, DDEV is the tool of choice for this purpose. It's very easy to work with.

To learn how to set up DDEV with Mautic, please review the documentation in the Contributors :xref:`Handbook`.
