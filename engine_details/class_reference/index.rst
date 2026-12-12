.. _doc_class_reference_primer:

មគ្គុទ្ទេសក៍ដំបូងសម្រាប់ឯកសារយោងថ្នាក់
=========================================

ទំព័រនេះពន្យល់ពីរបៀបសរសេរឯកសារយោងថ្នាក់ (Class reference)។ អ្នកនឹងរៀនពីកន្លែងដែលត្រូវសរសេរការពិពណ៌នាថ្មីសម្រាប់ថ្នាក់ (classes) វិធីសាស្ត្រ (methods) និងលក្ខណសម្បត្តិ (properties) សម្រាប់ប្រភេទ node ភ្ជាប់មកជាមួយរបស់ Godot។

.. seealso::

    ដើម្បីរៀនពីរបៀបដាក់ស្នើការផ្លាស់ប្តូររបស់អ្នកទៅកាន់គម្រោង Godot ដោយប្រើប្រព័ន្ធគ្រប់គ្រងកំណែ Git សូមមើល `ឯកសារណែនាំអំពីការរួមចំណែកឯកសារយោងថ្នាក់ <https://contributing.godotengine.org/en/latest/development/documentation/class_reference.html>`__។

ឯកសារយោងសម្រាប់ថ្នាក់នីមួយៗត្រូវបានផ្ទុកនៅក្នុងឯកសារ XML ដូចខាងក្រោម៖

.. code-block:: xml

    <class name="Node2D" inherits="CanvasItem" version="4.0">
        <brief_description>
            A 2D game object, inherited by all 2D-related nodes. Has a position, rotation, scale, and Z index.
        </brief_description>
        <description>
            A 2D game object, with a transform (position, rotation, and scale). All 2D nodes, including physics objects and sprites, inherit from Node2D. Use Node2D as a parent node to move, scale and rotate children in a 2D project. Also gives control of the node's render order.
        </description>
        <tutorials>
            <link title="Custom drawing in 2D">https://docs.godotengine.org/en/latest/tutorials/2d/custom_drawing_in_2d.html</link>
            <link title="All 2D Demos">https://github.com/godotengine/godot-demo-projects/tree/master/2d</link>
        </tutorials>
        <methods>
            <method name="apply_scale">
                <return type="void">
                </return>
                <argument index="0" name="ratio" type="Vector2">
                </argument>
                <description>
                    Multiplies the current scale by the [code]ratio[/code] vector.
                </description>
            </method>
            [...]
            <method name="translate">
                <return type="void">
                </return>
                <argument index="0" name="offset" type="Vector2">
                </argument>
                <description>
                    Translates the node by the given [code]offset[/code] in local coordinates.
                </description>
            </method>
        </methods>
        <members>
            <member name="global_position" type="Vector2" setter="set_global_position" getter="get_global_position">
                Global position.
            </member>
            [...]
            <member name="z_index" type="int" setter="set_z_index" getter="get_z_index" default="0">
                Z index. Controls the order in which the nodes render. A node with a higher Z index will display in front of others.
            </member>
        </members>
        <constants>
        </constants>
    </class>


វាចាប់ផ្តើមដោយការពិពណ៌នាសង្ខេប និងការពិពណ៌នាវែង។ នៅក្នុងឯកសារដែលបានបង្កើត ការពិពណ៌នាសង្ខេបតែងតែស្ថិតនៅផ្នែកខាងលើនៃទំព័រ ខណៈដែលការពិពណ៌នាវែងស្ថិតនៅខាងក្រោមបញ្ជីវិធីសាស្ត្រ អថេរ និងថេរ។ អ្នកអាចរកឃើញវិធីសាស្ត្រ អថេរសមាជិក ថេរ និងសញ្ញា (signals) នៅក្នុង node XML ដាច់ដោយឡែកពីគ្នា។

សម្រាប់ធាតុនីមួយៗ អ្នកត្រូវសិក្សាពីរបៀបដែលវាដំណើរការនៅក្នុងកូដប្រភពរបស់ Godot។ បន្ទាប់មក បំពេញឯកសាររបស់ពួកវាដោយបន្ថែម ឬកែលម្អអត្ថបទនៅក្នុងស្លាកទាំងនេះ៖

- ``<brief_description>``
- ``<description>``
- ``<constant>``
- ``<method>`` (នៅក្នុងស្លាក ``<description>`` របស់វា; ប្រភេទត្រឡប់ និងអាគុយម៉ង់មិនត្រូវការខ្សែអក្សរឯកសារដាច់ដោយឡែកទេ)
- ``<member>``
- ``<signal>`` (នៅក្នុងស្លាក ``<description>`` របស់វា; អាគុយម៉ង់មិនត្រូវការខ្សែអក្សរឯកសារដាច់ដោយឡែកទេ)
- ``<constant>``

សរសេរជាភាសាដែលច្បាស់លាស់ និងសាមញ្ញ។ តែងតែអនុវត្តតាម `គោលការណ៍ណែនាំក្នុងការសរសេរ <https://contributing.godotengine.org/en/latest/development/documentation/docs_writing_guidelines.html>`__
ដើម្បីរក្សាការពិពណ៌នារបស់អ្នកឱ្យខ្លី និងងាយស្រួលអាន។
**កុំទុកបន្ទាត់ទទេ** នៅក្នុងការពិពណ៌នា៖ បន្ទាត់នីមួយៗនៅក្នុងឯកសារ XML នឹងបង្កើតជាកថាខណ្ឌថ្មី ទោះបីជាវាទទេក៏ដោយ។

.. _doc_class_reference_editing_xml:

របៀបកែសម្រួល XML របស់ថ្នាក់
----------------------------

កែសម្រួលឯកសារសម្រាប់ថ្នាក់ដែលអ្នកបានជ្រើសរើសនៅក្នុង ``doc/classes/`` ដើម្បីធ្វើបច្ចុប្បន្នភាពឯកសារយោងថ្នាក់។ ថតឯកសារនេះមានឯកសារ XML មួយសម្រាប់ថ្នាក់នីមួយៗ។ XML រាយបញ្ជីថេរ និងវិធីសាស្ត្រដែលអ្នកនឹងឃើញនៅក្នុងឯកសារយោងថ្នាក់។ Godot បង្កើត និងធ្វើបច្ចុប្បន្នភាព XML ដោយស្វ័យប្រវត្តិ។

.. note:: សម្រាប់ម៉ូឌុលមួយចំនួននៅក្នុងកូដប្រភពរបស់ម៉ាស៊ីនហ្គេម អ្នកនឹងរកឃើញឯកសារ XML នៅក្នុងថត ``modules/<module_name>/doc_classes/`` ជំនួសវិញ។

កែសម្រួលវាដោយប្រើកម្មវិធីកែសម្រួលអត្ថបទដែលអ្នកចូលចិត្ត។ ប្រសិនបើអ្នកប្រើកម្មវិធីកែសម្រួលកូដ សូមប្រាកដថាប្រើ tabs សម្រាប់ការចូលបន្ទាត់ (indentation)។

ដើម្បីពិនិត្យមើលថាការកែប្រែដែលអ្នកបានធ្វើត្រឹមត្រូវនៅក្នុងឯកសារដែលបានបង្កើត សូមចូលទៅកាន់ថត ``doc/`` ហើយដំណើរការពាក្យបញ្ជា ``make rst``។
វានឹងបម្លែងឯកសារ XML ទៅជាទម្រង់ឯកសារអនឡាញ ហើយបង្ហាញកំហុសប្រសិនបើមានអ្វីមិនត្រឹមត្រូវ។

ម្យ៉ាងវិញទៀត អ្នកអាចបង្កើត (build) Godot ហើយបើកទំព័រដែលបានកែប្រែនៅក្នុងឯកសារយោងថ្នាក់ដែលភ្ជាប់មកជាមួយ។ ដើម្បីរៀនពីរបៀបចងក្រងម៉ាស៊ីនហ្គេម សូមអាន :ref:`មគ្គុទ្ទេសក៍ចងក្រង <toc-devel-compiling>`។

យើងសូមណែនាំឱ្យប្រើកម្មវិធីកែសម្រួលកូដដែលគាំទ្រឯកសារ XML ដូចជា Vim, Atom, Visual Studio Code,
Notepad++ ឬកម្មវិធីផ្សេងទៀត ដើម្បីកែសម្រួលឯកសារបានយ៉ាងងាយស្រួល។ អ្នកក៏អាចប្រើមុខងារស្វែងរករបស់ពួកវាដើម្បីស្វែងរកថ្នាក់ និងលក្ខណសម្បត្តិបានយ៉ាងឆាប់រហ័សផងដែរ។

.. tip::

    ប្រសិនបើអ្នកប្រើ Visual Studio Code អ្នកអាចដំឡើង
    `ផ្នែកបន្ថែម vscode-xml <https://marketplace.visualstudio.com/items?itemName=redhat.vscode-xml>`__
    ដើម្បីទទួលបានការពិនិត្យកំហុស (linting) សម្រាប់ឯកសារ XML នៃឯកសារយោងថ្នាក់។

.. _doc_class_reference_bbcode:

កែលម្អទ្រង់ទ្រាយដោយប្រើស្លាករចនាប័ទ្ម BBCode
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ឯកសារយោងថ្នាក់ XML របស់ Godot គាំទ្រស្លាកស្រដៀងនឹង BBCode សម្រាប់ការភ្ជាប់តំណ ក៏ដូចជាការធ្វើទ្រង់ទ្រាយអត្ថបទ និងកូដ។
នៅក្នុងតារាងខាងក្រោម អ្នកអាចស្វែងរកស្លាកដែលមាន ឧទាហរណ៍នៃការប្រើប្រាស់ និងលទ្ធផលបន្ទាប់ពីបម្លែងទៅជា reStructuredText។

ការភ្ជាប់តំណ
""""""""""""

រាល់ពេលដែលអ្នកភ្ជាប់ទៅកាន់សមាជិកនៃថ្នាក់ផ្សេងទៀត អ្នកត្រូវបញ្ជាក់ឈ្មោះថ្នាក់។
សម្រាប់តំណភ្ជាប់ទៅកាន់ថ្នាក់ដូចគ្នា ឈ្មោះថ្នាក់គឺជាជម្រើស និងអាចលុបចោលបាន។

+-------------------------------------------+-----------------------------------------+--------------------------------------------------------------+
| ស្លាក និងការពិពណ៌នា                       | ឧទាហរណ៍                                 | លទ្ធផល                                                       |
+===========================================+=========================================+==============================================================+
| | ``[Class]``                             | ``Move the [Sprite2D].``                | Move the :ref:`class_Sprite2D`.                              |
| | ភ្ជាប់ទៅកាន់ថ្នាក់                      |                                         |                                                              |
+-------------------------------------------+-----------------------------------------+--------------------------------------------------------------+
| | ``[annotation Class.name]``             | ``See [annotation @GDScript.@rpc].``    | See :ref:`@GDScript.@rpc <class_@GDScript_annotation_@rpc>`. |
| | ភ្ជាប់ទៅកាន់ចំណារពន្យល់                 |                                         |                                                              |
+-------------------------------------------+-----------------------------------------+--------------------------------------------------------------+
| | ``[constant Class.name]``               | ``See [constant Color.RED].``           | See :ref:`Color.RED <class_Color_constant_RED>`.             |
| | ភ្ជាប់ទៅកាន់ថេរ                         |                                         |                                                              |
+-------------------------------------------+-----------------------------------------+--------------------------------------------------------------+
| | ``[enum Class.name]``                   | ``See [enum Mesh.ArrayType].``          | See :ref:`Mesh.ArrayType <enum_Mesh_ArrayType>`.             |
| | ភ្ជាប់ទៅកាន់ enum                       |                                         |                                                              |
+-------------------------------------------+-----------------------------------------+--------------------------------------------------------------+
| | ``[member Class.name]``                 | ``Get [member Node2D.scale].``          | Get :ref:`Node2D.scale <class_Node2D_property_scale>`.       |
| | ភ្ជាប់ទៅកាន់សមាជិក                      |                                         |                                                              |
+-------------------------------------------+-----------------------------------------+--------------------------------------------------------------+
| | ``[method Class.name]``                 | ``Call [method Node3D.hide].``          | Call :ref:`Node3D.hide() <class_Node3D_method_hide>`.        |
| | ភ្ជាប់ទៅកាន់វិធីសាស្ត្រ                 |                                         |                                                              |
+-------------------------------------------+-----------------------------------------+--------------------------------------------------------------+
| | ``[constructor Class.name]``            | ``Use [constructor Color.Color].``      | Use :ref:`Color.Color <class_Color_constructor_Color>`.      |
| | ភ្ជាប់ទៅកាន់ constructor ភ្ជាប់មកជាមួយ  |                                         |                                                              |
+-------------------------------------------+-----------------------------------------+--------------------------------------------------------------+
| | ``[operator Class.name]``               | ``Use [operator Color.operator *].``    | Use :ref:`Color.operator * <class_Color_operator_mul_int>`.  |
| | ភ្ជាប់ទៅកាន់ operator ភ្ជាប់មកជាមួយ     |                                         |                                                              |
+-------------------------------------------+-----------------------------------------+--------------------------------------------------------------+
| | ``[signal Class.name]``                 | ``Emit [signal Node.renamed].``         | Emit :ref:`Node.renamed <class_Node_signal_renamed>`.        |
| | ភ្ជាប់ទៅកាន់សញ្ញា (signal)              |                                         |                                                              |
+-------------------------------------------+-----------------------------------------+--------------------------------------------------------------+
| | ``[theme_item Class.name]``             | ``See [theme_item Label.font].``        | See :ref:`Label.font <class_Label_theme_font_font>`.         |
| | ភ្ជាប់ទៅកាន់ធាតុ theme                  |                                         |                                                              |
+-------------------------------------------+-----------------------------------------+--------------------------------------------------------------+
| | ``[param name]``                        | ``Takes [param size] for the size.``    | Takes ``size`` for the size.                                 |
| | ឈ្មោះប៉ារ៉ាម៉ែត្រ (ជាកូដ)               |                                         |                                                              |
+-------------------------------------------+-----------------------------------------+--------------------------------------------------------------+

.. note::

    បច្ចុប្បន្នមានតែ :ref:`class_@GDScript` ប៉ុណ្ណោះដែលមានចំណារពន្យល់ (annotations)។

ការធ្វើទ្រង់ទ្រាយអត្ថបទ
"""""""""""""""""""""""

+-------------------------------------------+----------------------------------------------+------------------------------------+
| ស្លាក និងការពិពណ៌នា                       | ឧទាហរណ៍                                      | លទ្ធផល                             |
+===========================================+==============================================+====================================+
| | ``[br]``                                | | ``Line 1.[br]``                            | | Line 1.                          |
| | ចុះបន្ទាត់                              | | ``Line 2.``                                | | Line 2.                          |
+-------------------------------------------+----------------------------------------------+------------------------------------+
| | ``[lb]`` ``[rb]``                       | ``[lb]b[rb]text[lb]/b[rb]``                  | [b]text[/b]                        |
| | ``[`` និង ``]`` រៀងៗខ្លួន               |                                              |                                    |
+-------------------------------------------+----------------------------------------------+------------------------------------+
| | ``[b]`` ``[/b]``                        | ``Do [b]not[/b] call this method.``          | Do **not** call this method.       |
| | អក្សរដិត                                |                                              |                                    |
+-------------------------------------------+----------------------------------------------+------------------------------------+
| | ``[i]`` ``[/i]``                        | ``Returns the [i]global[/i] position.``      | Returns the *global* position.     |
| | អក្សរទ្រេត                              |                                              |                                    |
+-------------------------------------------+----------------------------------------------+------------------------------------+
| | ``[u]`` ``[/u]``                        | ``[u]Always[/u] use this method.``           | .. raw:: html                      |
| | គូសបន្ទាត់ពីក្រោម                       |                                              |                                    |
|                                           |                                              |     <u>Always</u> use this method. |
+-------------------------------------------+----------------------------------------------+------------------------------------+
| | ``[s]`` ``[/s]``                        | ``[s]Outdated information.[/s]``             | .. raw:: html                      |
| | គូសបន្ទាត់ឆូត                           |                                              |                                    |
|                                           |                                              |     <s>Outdated information.</s>   |
+-------------------------------------------+----------------------------------------------+------------------------------------+
| | ``[url]`` ``[/url]``                    | | ``[url]https://example.com[/url]``         | | https://example.com              |
| | តំណភ្ជាប់                               | | ``[url=https://example.com]Website[/url]`` | | `Website <https://example.com>`_ |
+-------------------------------------------+----------------------------------------------+------------------------------------+
| | ``[center]`` ``[/center]``              | ``[center]2 + 2 = 4[/center]``               | .. raw:: html                      |
| | តម្រឹមកណ្តាលផ្ដេក                       |                                              |                                    |
|                                           |                                              |     <center>2 + 2 = 4</center>     |
+-------------------------------------------+----------------------------------------------+------------------------------------+
| | ``[kbd]`` ``[/kbd]``                    | ``Press [kbd]Ctrl + C[/kbd].``               | Press :kbd:`Ctrl + C`.             |
| | ផ្លូវកាត់ក្តារចុច/កណ្តុរ                |                                              |                                    |
+-------------------------------------------+----------------------------------------------+------------------------------------+
| | ``[code]`` ``[/code]``                  | ``Returns [code]true[/code].``               | Returns ``true``.                  |
| | បំណែកកូដក្នុងបន្ទាត់                    |                                              |                                    |
+-------------------------------------------+----------------------------------------------+------------------------------------+

.. note::

    1. ស្លាកមួយចំនួនដែលត្រូវបានគាំទ្រដូចជា ``[color]`` និង ``[font]`` មិនត្រូវបានរាយនៅទីនេះទេ ពីព្រោះពួកវាមិនត្រូវបានណែនាំឱ្យប្រើនៅក្នុងឯកសារម៉ាស៊ីនហ្គេមឡើយ។
    2. ``[kbd]`` បិទដំណើរការ BBCode រហូតដល់កម្មវិធីញែក (parser) ជួប ``[/kbd]``។
    3. ``[code]`` បិទដំណើរការ BBCode រហូតដល់កម្មវិធីញែកជួប ``[/code]``។

ការធ្វើទ្រង់ទ្រាយប្លុកកូដ
"""""""""""""""""""""""""

មានជម្រើសពីរសម្រាប់ការធ្វើទ្រង់ទ្រាយប្លុកកូដ៖

1. ប្រើ ``[codeblock]`` ប្រសិនបើអ្នកចង់បន្ថែមឧទាហរណ៍សម្រាប់ភាសាជាក់លាក់មួយ។
2. ប្រើ ``[codeblocks]``, ``[gdscript]`` និង ``[csharp]`` ប្រសិនបើអ្នកចង់បន្ថែមឧទាហរណ៍ដូចគ្នាសម្រាប់ភាសាទាំងពីរ គឺ GDScript និង C#។

តាមលំនាំដើម ``[codeblock]`` រំលេចពណ៌វាក្យសម្ព័ន្ធ GDScript។ អ្នកអាចផ្លាស់ប្តូរវាបានដោយប្រើគុណលក្ខណៈ ``lang``។ ជម្រើសដែលគាំទ្របច្ចុប្បន្នគឺ៖

- ``[codeblock lang=text]`` បិទការរំលេចពណ៌វាក្យសម្ព័ន្ធ;
- ``[codeblock lang=gdscript]`` រំលេចពណ៌វាក្យសម្ព័ន្ធ GDScript;
- ``[codeblock lang=csharp]`` រំលេចពណ៌វាក្យសម្ព័ន្ធ C# (មានតែក្នុងកំណែ .NET ប៉ុណ្ណោះ)។

.. note::

    ``[codeblock]`` បិទដំណើរការ BBCode រហូតដល់កម្មវិធីញែកជួប ``[/codeblock]``។

ឧទាហរណ៍៖

.. code-block:: none

    [codeblock]
    func _ready():
        var sprite = get_node("Sprite2D")
        print(sprite.get_pos())
    [/codeblock]

នឹងបង្ហាញដូចនេះ៖

.. code-block:: gdscript

    func _ready():
        var sprite = get_node("Sprite2D")
        print(sprite.get_pos())

ប្រសិនបើអ្នកត្រូវការមានកំណែកូដខុសគ្នានៅក្នុង GDScript និង C# សូមប្រើ ``[codeblocks]`` ជំនួសវិញ។ ប្រសិនបើអ្នកប្រើ ``[codeblocks]`` អ្នកក៏ត្រូវតែមានស្លាកជាក់លាក់តាមភាសាយ៉ាងហោចណាស់មួយដែរ គឺ ``[gdscript]`` និង ``[csharp]``។

តែងតែសរសេរឧទាហរណ៍កូដ GDScript មុនជានិច្ច! អ្នកអាចប្រើ `ឧបករណ៍បកប្រែកូដសាកល្បងនេះ <https://github.com/HaSa1002/codetranslator>`_ ដើម្បីបង្កើនល្បឿនការងាររបស់អ្នក។

.. code-block:: none

    [codeblocks]
    [gdscript]
    func _ready():
        var sprite = get_node("Sprite2D")
        print(sprite.get_pos())
    [/gdscript]
    [csharp]
    public override void _Ready()
    {
        var sprite = GetNode("Sprite2D");
        GD.Print(sprite.GetPos());
    }
    [/csharp]
    [/codeblocks]

កូដខាងលើនឹងបង្ហាញដូចនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _ready():
        var sprite = get_node("Sprite2D")
        print(sprite.get_pos())

 .. code-tab:: csharp

    public override void _Ready()
    {
        var sprite = GetNode("Sprite2D");
        GD.Print(sprite.GetPos());
    }

ការធ្វើទ្រង់ទ្រាយកំណត់ចំណាំ និងការព្រមាន
""""""""""""""""""""""""""""""""""""""""

ដើម្បីបង្ហាញព័ត៌មានសំខាន់ៗ សូមបន្ថែមកថាខណ្ឌដែលចាប់ផ្តើមដោយ "[b]Note:[/b]" នៅចុងបញ្ចប់នៃការពិពណ៌នា៖

.. code-block:: none

    [b]Note:[/b] Only available when using the Forward+ renderer.

ដើម្បីបង្ហាញព័ត៌មានសំខាន់បំផុតដែលអាចបណ្តាលឱ្យមានបញ្ហាសុវត្ថិភាព ឬការបាត់បង់ទិន្នន័យ ប្រសិនបើមិនអនុវត្តតាមដោយប្រុងប្រយ័ត្ន សូមបន្ថែមកថាខណ្ឌដែលចាប់ផ្តើមដោយ "[b]Warning:[/b]" នៅចុងបញ្ចប់នៃការពិពណ៌នា៖

.. code-block:: none

    [b]Warning:[/b] If this property is set to [code]true[/code], it allows clients to execute arbitrary code on the server.

នៅក្នុងកថាខណ្ឌទាំងអស់ដែលបានពិពណ៌នាខាងលើ សូមប្រាកដថាសញ្ញាវណ្ណយុត្តគឺជាផ្នែកមួយនៃស្លាក BBCode ដើម្បីភាពស៊ីសង្វាក់គ្នា។

ការសម្គាល់ API ថាលែងប្រើ/សាកល្បង (deprecated/experimental)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ដើម្បីសម្គាល់ API ថាលែងប្រើ (deprecated) ឬកំពុងសាកល្បង (experimental) អ្នកត្រូវបន្ថែមគុណលក្ខណៈ XML ដែលត្រូវគ្នា។ តម្លៃនៃគុណលក្ខណៈត្រូវតែជាសារពន្យល់ពីមូលហេតុដែល API មិនត្រូវបានណែនាំ (គាំទ្រការសម្គាល់ BBCode) ឬខ្សែអក្សរទទេ (សារលំនាំដើមនឹងត្រូវបានប្រើ)។
ប្រសិនបើធាតុ API មួយត្រូវបានសម្គាល់ថាលែងប្រើ/សាកល្បង នោះវាត្រូវបានចាត់ទុកថាមានឯកសាររួចរាល់ ទោះបីជាការពិពណ៌នាទទេក៏ដោយ។

.. code-block:: xml

    <class name="Parallax2D" inherits="Node2D" experimental="This node is meant to replace [ParallaxBackground] and [ParallaxLayer]. The implementation may change in the future." xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="../class.xsd">
        [...]
    </class>

    <constant name="RESPONSE_USE_PROXY" value="305" enum="ResponseCode" deprecated="Many clients ignore this response code for security reasons. It is also deprecated by the HTTP standard.">
        HTTP status code [code]305 Use Proxy[/code].
    </constant>

    <member name="auto_translate" type="bool" setter="set_auto_translate" getter="is_auto_translating" deprecated="Use [member Node.auto_translate_mode] instead.">
        Toggles if any text should automatically change to its translated version depending on the current locale.
    </member>

    <method name="get_method_call_mode" qualifiers="const" deprecated="Use [member AnimationMixer.callback_mode_method] instead.">
        <return type="int" enum="AnimationPlayer.AnimationMethodCallMode" />
        <description>
            Returns the call mode used for "Call Method" tracks.
        </description>
    </method>
