:allow_comments: False

.. _doc_user_interface:

ចំណុចប្រទាក់អ្នកប្រើ (UI)
=========================

នៅក្នុងផ្នែកនេះនៃមេរៀន យើងពន្យល់ពីមូលដ្ឋានគ្រឹះនៃការបង្កើតចំណុចប្រទាក់អ្នកប្រើក្រាហ្វិក (GUI) នៅក្នុង Godot។

សមាសធាតុផ្សំ UI
----------------

ដូចអ្វីៗផ្សេងទៀតនៅក្នុង Godot ដែរ ចំណុចប្រទាក់អ្នកប្រើត្រូវបានបង្កើតឡើងដោយប្រើ node ជាពិសេសគឺ node :ref:`Control <class_Control>`។ មានប្រភេទ control ជាច្រើនផ្សេងៗគ្នា ដែលមានប្រយោជន៍សម្រាប់ការបង្កើតប្រភេទ GUI ជាក់លាក់។ ដើម្បីភាពងាយស្រួល យើងអាចបែងចែកពួកវាជាពីរក្រុមគឺ៖ ខ្លឹមសារ (content) និងប្លង់ (layout)។

Control សម្រាប់ខ្លឹមសារទូទៅរួមមាន៖

* :ref:`Buttons <class_Button>`
* :ref:`Labels <class_Label>`
* :ref:`LineEdits <class_LineEdit>` និង :ref:`TextEdits <class_TextEdit>`

Control សម្រាប់ប្លង់ទូទៅរួមមាន៖

* :ref:`BoxContainers <class_BoxContainer>`
* :ref:`MarginContainers <class_MarginContainer>`
* :ref:`ScrollContainers <class_ScrollContainer>`
* :ref:`TabContainers <class_TabContainer>`
* :ref:`Popups <class_Popup>`

ទំព័រខាងក្រោមពន្យល់ពីមូលដ្ឋានគ្រឹះនៃការប្រើប្រាស់ control ទាំងនោះ។

.. toctree::
   :maxdepth: 1
   :name: toc-gui-basics

   size_and_anchors
   gui_containers
   custom_gui_controls
   gui_navigation
   control_node_gallery

ការតុបតែង GUI និង Theme
------------------------

Godot មានប្រព័ន្ធ skinning/theming ដ៏ស៊ីជម្រៅសម្រាប់ control node។ ទំព័រនៅក្នុងផ្នែកនេះពន្យល់ពីអត្ថប្រយោជន៍នៃប្រព័ន្ធនោះ និងរបៀបដំឡើងវានៅក្នុងគម្រោងរបស់អ្នក។

.. toctree::
   :maxdepth: 1
   :name: toc-gui-skinning

   gui_skinning
   gui_using_theme_editor
   gui_theme_type_variations
   gui_using_fonts

មេរៀនអំពី Control node
-----------------------

អត្ថបទខាងក្រោមគ្របដណ្តប់លើព័ត៌មានលម្អិតជាក់លាក់នៃការប្រើប្រាស់ control node នីមួយៗ។

.. toctree::
   :maxdepth: 1
   :name: toc-control-nodes-tutorials

   bbcode_in_richtextlabel

ការបង្កើតកម្មវិធី
-----------------

Godot ក៏អាចត្រូវបានប្រើដើម្បីបង្កើតកម្មវិធី (ជំនួសឱ្យហ្គេម) ផងដែរ។

.. toctree::
   :maxdepth: 1
   :name: toc-applications

   creating_applications
