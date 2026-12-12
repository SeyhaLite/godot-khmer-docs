:article_outdated: True

.. _doc_3d_gizmo_plugins:

កម្មវិធីបន្ថែម 3D gizmo (3D gizmo plugins)
==========================================

សេចក្តីផ្តើម
------------

កម្មវិធីបន្ថែម 3D gizmo ត្រូវបានប្រើប្រាស់ដោយកម្មវិធីកែសម្រួល និងកម្មវិធីបន្ថែមផ្ទាល់ខ្លួន ដើម្បីកំណត់
gizmo ដែលភ្ជាប់ទៅនឹងប្រភេទ node ណាមួយនៃ Node3D។

មេរៀននេះបង្ហាញពីវិធីសាស្រ្តសំខាន់ពីរក្នុងការកំណត់ gizmo ផ្ទាល់ខ្លួនរបស់អ្នក។
ជម្រើសទីមួយដំណើរការបានល្អសម្រាប់ gizmo សាមញ្ញ និងបង្កើតភាពរញ៉េរញ៉ៃតិចតួចនៅក្នុង
រចនាសម្ព័ន្ធកម្មវិធីបន្ថែមរបស់អ្នក ហើយជម្រើសទីពីរនឹងអនុញ្ញាតឱ្យអ្នករក្សាទុកទិន្នន័យមួយចំនួនសម្រាប់ gizmo នីមួយៗ។

.. note:: មេរៀននេះសន្មតថាអ្នកដឹងពីរបៀបបង្កើតកម្មវិធីបន្ថែមទូទៅរួចហើយ។ ប្រសិនបើ
          មិនប្រាកដ សូមយោងទៅទំព័រ :ref:`doc_making_plugins`។

EditorNode3DGizmoPlugin
-----------------------

មិនថាយើងជ្រើសរើសវិធីសាស្រ្តណាក៏ដោយ យើងនឹងត្រូវបង្កើត
:ref:`EditorNode3DGizmoPlugin <class_EditorNode3DGizmoPlugin>` ថ្មីមួយ។ វានឹងអនុញ្ញាត
ឱ្យយើងកំណត់ឈ្មោះសម្រាប់ប្រភេទ gizmo ថ្មី និងកំណត់ឥរិយាបថផ្សេងទៀត ដូចជាថាតើ
gizmo អាចត្រូវបានលាក់ឬអត់។

នេះគឺជាការរៀបចំមូលដ្ឋាន៖

::

    # my_custom_gizmo_plugin.gd
    extends EditorNode3DGizmoPlugin


    func _get_gizmo_name():
        return "CustomNode"


::

    # MyCustomEditorPlugin.gd
    @tool
    extends EditorPlugin


    const MyCustomGizmoPlugin = preload("res://addons/my-addon/my_custom_gizmo_plugin.gd")

    var gizmo_plugin = MyCustomGizmoPlugin.new()


    func _enter_tree():
        add_node_3d_gizmo_plugin(gizmo_plugin)


    func _exit_tree():
        remove_node_3d_gizmo_plugin(gizmo_plugin)


សម្រាប់ gizmo សាមញ្ញ ការទទួលមរតកពី :ref:`EditorNode3DGizmoPlugin <class_EditorNode3DGizmoPlugin>`
គឺគ្រប់គ្រាន់ហើយ។ ប្រសិនបើអ្នកចង់រក្សាទុកទិន្នន័យមួយចំនួនសម្រាប់ gizmo នីមួយៗ អ្នកគួរតែប្រើវិធីសាស្រ្តទីពីរ។


វិធីសាស្រ្តសាមញ្ញ
-----------------

ជំហានដំបូងគឺនៅក្នុងកម្មវិធីបន្ថែម gizmo ផ្ទាល់ខ្លួនរបស់យើង សូម override វិធីសាស្រ្ត :ref:`_has_gizmo()<class_EditorNode3DGizmoPlugin_private_method__has_gizmo>`
ដើម្បីឱ្យវាត្រឡប់តម្លៃ ``true`` នៅពេលដែលប៉ារ៉ាម៉ែត្រ node គឺជាប្រភេទគោលដៅរបស់យើង។

::

    # ...


    func _has_gizmo(node):
        return node is MyCustomNode3D


    # ...

បន្ទាប់មកយើងអាច override វិធីសាស្រ្តដូចជា :ref:`_redraw()<class_EditorNode3DGizmoPlugin_private_method__redraw>`
ឬវិធីសាស្រ្តទាំងអស់ដែលទាក់ទងនឹង handle។

::

    # ...


    func _init():
        create_material("main", Color(1, 0, 0))
        create_handle_material("handles")


    func _redraw(gizmo):
        gizmo.clear()

        var node3d = gizmo.get_node_3d()

        var lines = PackedVector3Array()

        lines.push_back(Vector3(0, 1, 0))
        lines.push_back(Vector3(0, node3d.my_custom_value, 0))

        var handles = PackedVector3Array()

        handles.push_back(Vector3(0, 1, 0))
        handles.push_back(Vector3(0, node3d.my_custom_value, 0))

        gizmo.add_lines(lines, get_material("main", gizmo), false)
        gizmo.add_handles(handles, get_material("handles", gizmo), [])


    # ...

សូមចំណាំថាយើងបានបង្កើត material នៅក្នុងវិធីសាស្រ្ត ``_init`` ហើយទាញយកវានៅក្នុងវិធីសាស្រ្ត ``_redraw``
ដោយប្រើ :ref:`get_material() <class_EditorNode3DGizmoPlugin_method_get_material>`។ វិធីសាស្រ្តនេះ
ទាញយកទម្រង់មួយនៃ material អាស្រ័យលើស្ថានភាពរបស់ gizmo
(ត្រូវបានជ្រើសរើស និង/ឬ អាចកែសម្រួលបាន)។

ដូច្នេះកម្មវិធីបន្ថែមចុងក្រោយនឹងមានរូបរាងប្រហែលដូចនេះ៖

::

    extends EditorNode3DGizmoPlugin


    const MyCustomNode3D = preload("res://addons/my-addon/my_custom_node_3d.gd")


    func _init():
        create_material("main", Color(1,0,0))
        create_handle_material("handles")


    func _has_gizmo(node):
        return node is MyCustomNode3D


    func _redraw(gizmo):
        gizmo.clear()

        var node3d = gizmo.get_node_3d()

        var lines = PackedVector3Array()

        lines.push_back(Vector3(0, 1, 0))
        lines.push_back(Vector3(0, node3d.my_custom_value, 0))

        var handles = PackedVector3Array()

        handles.push_back(Vector3(0, 1, 0))
        handles.push_back(Vector3(0, node3d.my_custom_value, 0))

        gizmo.add_lines(lines, get_material("main", gizmo), false)
        gizmo.add_handles(handles, get_material("handles", gizmo), [])


    # You should implement the rest of handle-related callbacks
    # (_get_handle_name(), _get_handle_value(), _commit_handle(), ...).

សូមចំណាំថាយើងទើបតែបានបន្ថែម handles មួយចំនួននៅក្នុងវិធីសាស្រ្ត ``_redraw`` ប៉ុន្តែយើងនៅតែត្រូវអនុវត្ត
callbacks ដែលទាក់ទងនឹង handle ដែលនៅសល់នៅក្នុង :ref:`EditorNode3DGizmoPlugin <class_EditorNode3DGizmoPlugin>`
ដើម្បីទទួលបាន handles ដែលដំណើរការបានត្រឹមត្រូវ។

វិធីសាស្រ្តជំនួស
-----------------

ក្នុងករណីខ្លះ យើងចង់ផ្តល់នូវការអនុវត្តផ្ទាល់ខ្លួនរបស់យើងសម្រាប់ :ref:`EditorNode3DGizmo<class_EditorNode3DGizmo>`
ប្រហែលជាដោយសារយើងចង់រក្សាទុកស្ថានភាព (state) មួយចំនួននៅក្នុង gizmo នីមួយៗ ឬដោយសារយើងកំពុងបម្លែង
កម្មវិធីបន្ថែម gizmo ចាស់ ហើយយើងមិនចង់ឆ្លងកាត់ដំណើរការសរសេរឡើងវិញ។

ក្នុងករណីទាំងនេះ អ្វីដែលយើងត្រូវធ្វើគឺនៅក្នុងកម្មវិធីបន្ថែម gizmo ថ្មីរបស់យើង សូម override
:ref:`_create_gizmo()<class_EditorNode3DGizmoPlugin_private_method__create_gizmo>` ដើម្បីឱ្យវាត្រឡប់ការអនុវត្ត gizmo ផ្ទាល់ខ្លួនរបស់យើង
សម្រាប់ Node3D nodes ដែលយើងចង់កំណត់គោលដៅ។

::

    # my_custom_gizmo_plugin.gd
    extends EditorNode3DGizmoPlugin


    const MyCustomNode3D = preload("res://addons/my-addon/my_custom_node_3d.gd")
    const MyCustomGizmo = preload("res://addons/my-addon/my_custom_gizmo.gd")


    func _init():
        create_material("main", Color(1, 0, 0))
        create_handle_material("handles")


    func _create_gizmo(node):
        if node is MyCustomNode3D:
            return MyCustomGizmo.new()
        else:
            return null

តាមវិធីនេះ តក្កវិជ្ជា gizmo និងវិធីសាស្រ្តគូរទាំងអស់អាចត្រូវបានអនុវត្តនៅក្នុង class ថ្មីដែលទទួលមរតកពី
:ref:`EditorNode3DGizmo<class_EditorNode3DGizmo>` ដូចខាងក្រោម៖

::

    # my_custom_gizmo.gd
    extends EditorNode3DGizmo


    # You can store data in the gizmo itself (more useful when working with handles).
    var gizmo_size = 3.0


    func _redraw():
        clear()

        var node3d = get_node_3d()

        var lines = PackedVector3Array()

        lines.push_back(Vector3(0, 1, 0))
        lines.push_back(Vector3(gizmo_size, node3d.my_custom_value, 0))

        var handles = PackedVector3Array()

        handles.push_back(Vector3(0, 1, 0))
        handles.push_back(Vector3(gizmo_size, node3d.my_custom_value, 0))

        var material = get_plugin().get_material("main", self)
        add_lines(lines, material, false)

        var handles_material = get_plugin().get_material("handles", self)
        add_handles(handles, handles_material, [])


    # You should implement the rest of handle-related callbacks
    # (_get_handle_name(), _get_handle_value(), _commit_handle(), ...).

សូមចំណាំថាយើងទើបតែបានបន្ថែម handles មួយចំនួននៅក្នុងវិធីសាស្រ្ត ``_redraw`` ប៉ុន្តែយើងនៅតែត្រូវអនុវត្ត
callbacks ដែលទាក់ទងនឹង handle ដែលនៅសល់នៅក្នុង :ref:`EditorNode3DGizmo<class_EditorNode3DGizmo>`
ដើម្បីទទួលបាន handles ដែលដំណើរការបានត្រឹមត្រូវ។
