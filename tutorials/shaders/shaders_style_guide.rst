.. _doc_shaders_style_guide:

មគ្គុទ្ទេសក៍រចនាប័ទ្ម Shaders
===============================

មគ្គុទ្ទេសក៍រចនាប័ទ្មនេះរាយបញ្ជីទម្លាប់ (conventions) ដើម្បីសរសេរ shaders ឱ្យបានស្អាត។ គោលដៅគឺដើម្បីលើកទឹកចិត្តឱ្យសរសេរកូដស្អាត ងាយស្រួលអាន និងលើកកម្ពស់ភាពស៊ីសង្វាក់គ្នានៅទូទាំងគម្រោង ការពិភាក្សា និងមេរៀននានា។ សង្ឃឹមថា នេះក៏នឹងជួយគាំទ្រដល់ការអភិវឌ្ឍឧបករណ៍រៀបចំទម្រង់កូដដោយស្វ័យប្រវត្តិ (auto-formatting tools) ផងដែរ។

ដោយសារភាសា shader របស់ Godot មានភាពជិតស្និទ្ធនឹងភាសារចនាប័ទ្ម C និង GLSL មគ្គុទ្ទេសក៍នេះត្រូវបានបំផុសគំនិតដោយការរៀបចំទម្រង់ GLSL ផ្ទាល់របស់ Godot។ អ្នកអាចមើលឧទាហរណ៍នៃឯកសារ GLSL នៅក្នុងកូដប្រភពរបស់ Godot `នៅទីនេះ <https://github.com/godotengine/godot/blob/master/drivers/gles3/shaders/>`__។

មគ្គុទ្ទេសក៍រចនាប័ទ្មមិនមានន័យជាច្បាប់តឹងរ៉ឹងដែលមិនអាចបត់បែនបាននោះទេ។ ជួនកាល អ្នកប្រហែលជាមិនអាចអនុវត្តតាមគោលការណ៍ណែនាំមួយចំនួនខាងក្រោមបានទេ។ នៅពេលរឿងនោះកើតឡើង សូមប្រើការវិនិច្ឆ័យដ៏ល្អបំផុតរបស់អ្នក ហើយសួរអ្នកអភិវឌ្ឍន៍ផ្សេងទៀតសម្រាប់យោបល់។

ជាទូទៅ ការរក្សាកូដរបស់អ្នកឱ្យមានភាពស៊ីសង្វាក់គ្នានៅក្នុងគម្រោងរបស់អ្នក និងនៅក្នុងក្រុមរបស់អ្នក គឺសំខាន់ជាងការអនុវត្តតាមមគ្គុទ្ទេសក៍នេះគ្រប់ចំណុច។

.. note:: shader editor ដែលភ្ជាប់មកជាមួយរបស់ Godot ប្រើប្រាស់ទម្លាប់ទាំងនេះជាច្រើនតាមលំនាំដើម។ អនុញ្ញាតឱ្យវាជួយអ្នក។

នេះគឺជាឧទាហរណ៍ shader ពេញលេញដោយផ្អែកលើគោលការណ៍ណែនាំទាំងនេះ៖

.. code-block:: glsl

    shader_type canvas_item;
    // Screen-space shader to adjust a 2D scene's brightness, contrast
    // and saturation. Taken from
    // https://github.com/godotengine/godot-demo-projects/blob/master/2d/screen_space_shaders/shaders/BCS.gdshader

    uniform sampler2D screen_texture : hint_screen_texture, filter_linear_mipmap;
    uniform float brightness = 0.8;
    uniform float contrast = 1.5;
    uniform float saturation = 1.8;

    void fragment() {
        vec3 c = textureLod(screen_texture, SCREEN_UV, 0.0).rgb;

        c.rgb = mix(vec3(0.0), c.rgb, brightness);
        c.rgb = mix(vec3(0.5), c.rgb, contrast);
        c.rgb = mix(vec3(dot(vec3(1.0), c.rgb) * 0.33333), c.rgb, saturation);

        COLOR.rgb = c;
    }

ការរៀបចំទម្រង់ (Formatting)
----------------------------

ការអ៊ិនកូដ និងតួអក្សរពិសេស
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* ប្រើតួអក្សរ line feed (**LF**) ដើម្បីផ្តាច់បន្ទាត់ មិនមែន CRLF ឬ CR ទេ។ *(លំនាំដើមរបស់ editor)*
* ប្រើតួអក្សរ line feed មួយនៅចុងឯកសារនីមួយៗ។ *(លំនាំដើមរបស់ editor)*
* ប្រើការអ៊ិនកូដ **UTF-8** ដោយគ្មាន `byte order mark <https://en.wikipedia.org/wiki/Byte_order_mark>`_។ *(លំនាំដើមរបស់ editor)*
* ប្រើ **Tabs** ជំនួសឱ្យ spaces សម្រាប់ការចូលបន្ទាត់ (indentation)។ *(លំនាំដើមរបស់ editor)*

ការចូលបន្ទាត់ (Indentation)
~~~~~~~~~~~~~~~~~~~~~~~~~~~

កម្រិតចូលបន្ទាត់នីមួយៗគួរតែធំជាងប្លុកដែលផ្ទុកវាចំនួនមួយ tab។

**ល្អ**៖

.. code-block:: glsl

    void fragment() {
        COLOR = vec3(1.0, 1.0, 1.0);
    }

**មិនល្អ**៖

.. code-block:: glsl

    void fragment() {
            COLOR = vec3(1.0, 1.0, 1.0);
    }

ប្រើកម្រិតចូលបន្ទាត់ 2 កម្រិតដើម្បីបែងចែកបន្ទាត់បន្ត (continuation lines) ពីប្លុកកូដធម្មតា។

**ល្អ**៖

.. code-block:: glsl

    vec2 st = vec2(
            atan(NORMAL.x, NORMAL.z),
            acos(NORMAL.y));

**មិនល្អ**៖

.. code-block:: glsl

    vec2 st = vec2(
        atan(NORMAL.x, NORMAL.z),
        acos(NORMAL.y));


ការផ្តាច់បន្ទាត់ និងបន្ទាត់ទទេ
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

សម្រាប់ច្បាប់ចូលបន្ទាត់ទូទៅ សូមអនុវត្តតាម `"1TBS Style" <https://en.wikipedia.org/wiki/Indentation_style#Variant:_1TBS_(OTBS)>`_ ដែលណែនាំឱ្យដាក់ដង្កៀបរមូល ``{`` ដែលភ្ជាប់ជាមួយ control statement នៅលើបន្ទាត់ដូចគ្នា។ តែងតែប្រើដង្កៀប ``{}`` សម្រាប់ statements ទោះបីជាពួកវាមានតែមួយបន្ទាត់ក៏ដោយ។ នេះធ្វើឱ្យពួកវាកាន់តែងាយស្រួលក្នុងការ refactor និងចៀសវាងកំហុសនៅពេលបន្ថែមបន្ទាត់ទៀតទៅក្នុង ``if`` statement ឬស្រដៀងគ្នា។

**ល្អ**៖

.. code-block:: glsl

    void fragment() {
        if (true) {
            // ...
        }
    }

**មិនល្អ**៖

.. code-block:: glsl

    void fragment()
    {
        if (true)
            // ...
    }

បន្ទាត់ទទេ
~~~~~~~~~~

ហ៊ុមព័ទ្ធការកំណត់អនុគមន៍ដោយបន្ទាត់ទទេមួយ (និងមួយគត់)៖

.. code-block:: glsl

    void do_something() {
        // ...
    }

    void fragment() {
        // ...
    }

ប្រើបន្ទាត់ទទេមួយ (និងមួយគត់) នៅខាងក្នុងអនុគមន៍ដើម្បីបំបែកផ្នែកតក្កវិជ្ជា។

ប្រវែងបន្ទាត់
~~~~~~~~~~~~~

រក្សាបន្ទាត់កូដនីមួយៗឱ្យនៅក្រោម 100 តួអក្សរ។

ប្រសិនបើអ្នកអាច សូមព្យាយាមរក្សាបន្ទាត់ឱ្យនៅក្រោម 80 តួអក្សរ។ នេះជួយឱ្យអានកូដនៅលើអេក្រង់តូច និងជាមួយ shaders ពីរដែលបើកទន្ទឹមគ្នានៅក្នុងកម្មវិធីកែសម្រួលអត្ថបទខាងក្រៅ។ ឧទាហរណ៍ នៅពេលមើល differential revision។

មួយ statement ក្នុងមួយបន្ទាត់
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

កុំបញ្ចូល statements ច្រើននៅលើបន្ទាត់តែមួយ។

**ល្អ**៖

.. code-block:: glsl

    void fragment() {
        ALBEDO = vec3(1.0);
        EMISSION = vec3(1.0);
    }

**មិនល្អ**៖

.. code-block:: glsl

    void fragment() {
        ALBEDO = vec3(1.0); EMISSION = vec3(1.0);
    }

ករណីលើកលែងតែមួយគត់ចំពោះច្បាប់នោះគឺ ternary operator៖

.. code-block:: glsl

   void fragment() {
        bool should_be_white = true;
        ALBEDO = should_be_white ? vec3(1.0) : vec3(0.0);
    }

គម្លាតមតិយោបល់ (Comment spacing)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

មតិយោបល់ធម្មតាគួរតែចាប់ផ្តើមដោយដកឃ្លាមួយ ប៉ុន្តែមិនមែនកូដដែលអ្នក comment out នោះទេ។ នេះជួយបែងចែកមតិយោបល់អត្ថបទពីកូដដែលត្រូវបានបិទ។

**ល្អ**៖

.. code-block:: glsl

    // This is a comment.
    //return;

**មិនល្អ**៖

.. code-block:: glsl

    //This is a comment.
    // return;

កុំប្រើវាក្យសម្ព័ន្ធមតិយោបល់ច្រើនបន្ទាត់ ប្រសិនបើមតិយោបល់របស់អ្នកអាចដាក់នៅលើបន្ទាត់តែមួយបាន៖

.. code-block:: glsl

    /* This is another comment. */

.. note::

   នៅក្នុង shader editor ដើម្បីធ្វើឱ្យកូដដែលបានជ្រើសរើសក្លាយជាមតិយោបល់ (ឬដកមតិយោបល់ចេញ) សូមចុច :kbd:`Ctrl + K`។ មុខងារនេះបន្ថែម ឬដក ``//`` នៅដើមបន្ទាត់ដែលបានជ្រើសរើស។

មតិយោបល់ឯកសារ (Documentation comments)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ប្រើទម្រង់ខាងក្រោមសម្រាប់មតិយោបល់ឯកសារនៅខាងលើ uniforms ជាមួយសញ្ញាផ្កាយនាំមុខ **ពីរ** (``/**``) និងសញ្ញាផ្កាយបន្តនៅលើបន្ទាត់នីមួយៗ៖

.. code-block:: glsl

    /**
     * This is a documentation comment.
     * These lines will appear in the inspector when hovering the shader parameter
     * named "Something".
     * You can use [b]BBCode[/b] [i]formatting[/i] in the comment.
     */
    uniform int something = 1;

មតិយោបល់ទាំងនេះនឹងបង្ហាញនៅពេលដាក់ទស្សន៍ទ្រនិចលើលក្ខណៈសម្បត្តិមួយនៅក្នុង inspector។ ប្រសិនបើអ្នកមិនចង់ឱ្យមតិយោបល់បង្ហាញនៅក្នុង inspector ទេ សូមប្រើវាក្យសម្ព័ន្ធមតិយោបល់ស្តង់ដារជំនួសវិញ (``// ...`` ឬ ``/* ... */`` ដែលមានសញ្ញាផ្កាយនាំមុខតែមួយ)។

ដកឃ្លា (Whitespace)
~~~~~~~~~~~~~~~~~~~~

តែងតែប្រើដកឃ្លាមួយនៅជុំវិញប្រមាណវិធី (operators) និងបន្ទាប់ពីសញ្ញាក្បៀស។ ម្យ៉ាងទៀត ចៀសវាងដកឃ្លាដែលមិនចាំបាច់នៅក្នុងការហៅអនុគមន៍។

**ល្អ**៖

.. code-block:: glsl

    COLOR.r = 5.0;
    COLOR.r = COLOR.g + 0.1;
    COLOR.b = some_function(1.0, 2.0);

**មិនល្អ**៖

.. code-block:: glsl

    COLOR.r=5.0;
    COLOR.r = COLOR.g+0.1;
    COLOR.b = some_function (1.0,2.0);

កុំប្រើដកឃ្លាដើម្បីតម្រឹមកន្សោមបញ្ឈរ៖

.. code-block:: glsl

    ALBEDO.r   = 1.0;
    EMISSION.r = 1.0;

ចំនួនទសភាគ (Floating-point numbers)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

តែងតែបញ្ជាក់យ៉ាងហោចណាស់មួយខ្ទង់សម្រាប់ទាំងផ្នែកគត់ និងផ្នែកទសភាគ។ នេះធ្វើឱ្យវាកាន់តែងាយស្រួលក្នុងការបែងចែកចំនួនទសភាគពីចំនួនគត់ ក៏ដូចជាបែងចែកលេខធំជាង 1 ពីលេខតូចជាង 1។

**ល្អ**៖

.. code-block:: glsl

    void fragment() {
        ALBEDO.rgb = vec3(5.0, 0.1, 0.2);
    }

**មិនល្អ**៖

.. code-block:: glsl

    void fragment() {
        ALBEDO.rgb = vec3(5., .1, .2);
    }

ការចូលប្រើសមាជិក vector
------------------------

ប្រើ ``r``, ``g``, ``b``, និង ``a`` នៅពេលចូលប្រើសមាជិករបស់ vector ប្រសិនបើវាផ្ទុកពណ៌។ ប្រសិនបើ vector ផ្ទុកអ្វីផ្សេងទៀតក្រៅពីពណ៌ សូមប្រើ ``x``, ``y``, ``z``, និង ``w``។ នេះអនុញ្ញាតឱ្យអ្នកដែលកំពុងអានកូដរបស់អ្នកយល់កាន់តែច្បាស់អំពីអ្វីដែលទិន្នន័យមូលដ្ឋានតំណាងឱ្យ។

**ល្អ**៖

.. code-block:: glsl

    COLOR.rgb = vec3(5.0, 0.1, 0.2);

**មិនល្អ**៖

.. code-block:: glsl

    COLOR.xyz = vec3(5.0, 0.1, 0.2);

ទម្លាប់នៃការដាក់ឈ្មោះ (Naming conventions)
------------------------------------------

ទម្លាប់នៃការដាក់ឈ្មោះទាំងនេះអនុវត្តតាមរចនាប័ទ្ម Godot Engine។ ការបំពានលើចំណុចទាំងនេះនឹងធ្វើឱ្យកូដរបស់អ្នកប៉ះទង្គិចជាមួយទម្លាប់នៃការដាក់ឈ្មោះដែលភ្ជាប់មកជាមួយ ដែលនាំឱ្យមានកូដមិនស៊ីសង្វាក់គ្នា។

អនុគមន៍ និងអថេរ
~~~~~~~~~~~~~~~~

ប្រើ snake\_case ដើម្បីដាក់ឈ្មោះអនុគមន៍ និងអថេរ៖

.. code-block:: glsl

   void some_function() {
        float some_variable = 0.5;
   }

ថេរ (Constants)
~~~~~~~~~~~~~~~~

សរសេរថេរជាមួយ CONSTANT\_CASE ពោលគឺជាអក្សរធំទាំងអស់ដោយមានសញ្ញាគូសក្រោម (\_) ដើម្បីបំបែកពាក្យ៖

.. code-block:: glsl

    const float GOLDEN_RATIO = 1.618;

Preprocessor directives
~~~~~~~~~~~~~~~~~~~~~~~

:ref:`doc_shader_preprocessor` directives គួរតែត្រូវបានសរសេរជា CONSTANT_CASE។ Directives គួរតែត្រូវបានសរសេរដោយគ្មានការចូលបន្ទាត់នៅពីមុខពួកវាទេ ទោះបីជាស្ថិតនៅក្នុងអនុគមន៍ក៏ដោយ។

ដើម្បីរក្សាលំហូរធម្មជាតិនៃការចូលបន្ទាត់នៅពេលកំហុស shader ត្រូវបានបោះពុម្ពទៅ console ការចូលបន្ទាត់បន្ថែម **មិនគួរ** ត្រូវបានបន្ថែមនៅក្នុងប្លុក ``#if``, ``#ifdef`` ឬ ``#ifndef`` ឡើយ៖

**ល្អ**៖

.. code-block:: glsl

    #define HEIGHTMAP_ENABLED

    void fragment() {
        vec2 position = vec2(1.0, 2.0);

    #ifdef HEIGHTMAP_ENABLED
        sample_heightmap(position);
    #endif
    }

**មិនល្អ**៖

.. code-block:: glsl

    #define heightmap_enabled

    void fragment() {
        vec2 position = vec2(1.0, 2.0);

        #ifdef heightmap_enabled
            sample_heightmap(position);
        #endif
    }

ការអនុវត្តការរៀបចំទម្រង់ដោយស្វ័យប្រវត្តិ
------------------------------------------

ដើម្បីរៀបចំទម្រង់ឯកសារ shader ដោយស្វ័យប្រវត្តិ អ្នកអាចប្រើ `clang-format <https://clang.llvm.org/docs/ClangFormat.html>`__ នៅលើឯកសារ ``.gdshader`` មួយ ឬច្រើន ព្រោះវាក្យសម្ព័ន្ធគឺជិតស្និទ្ធគ្រប់គ្រាន់ទៅនឹងភាសារចនាប័ទ្ម C។

ទោះជាយ៉ាងណាក៏ដោយ រចនាប័ទ្មលំនាំដើមនៅក្នុង clang-format មិនអនុវត្តតាមមគ្គុទ្ទេសក៍រចនាប័ទ្មនេះទេ ដូច្នេះអ្នកត្រូវរក្សាទុកឯកសារនេះជា ``.clang-format`` នៅក្នុងថត root នៃគម្រោងរបស់អ្នក៖

.. code-block:: yaml

    BasedOnStyle: LLVM
    AlignAfterOpenBracket: DontAlign
    AlignOperands: DontAlign
    AlignTrailingComments:
      Kind: Never
      OverEmptyLines: 0
    AllowAllParametersOfDeclarationOnNextLine: false
    AllowShortFunctionsOnASingleLine: Inline
    BreakConstructorInitializers: AfterColon
    ColumnLimit: 0
    ContinuationIndentWidth: 8
    IndentCaseLabels: true
    IndentWidth: 4
    InsertBraces: true
    KeepEmptyLinesAtTheStartOfBlocks: false
    RemoveSemicolon: true
    SpacesInLineCommentPrefix:
      Minimum: 0 # We want a minimum of 1 for comments, but allow 0 for disabled code.
      Maximum: -1
    TabWidth: 4
    UseTab: Always

ខណៈពេលដែលនៅក្នុង root នៃគម្រោង អ្នកអាចហៅ ``clang-format -i path/to/shader.gdshader`` នៅក្នុង terminal ដើម្បីរៀបចំទម្រង់ឯកសារ shader តែមួយ ឬ ``clang-format -i path/to/folder/*.gdshader`` ដើម្បីរៀបចំទម្រង់ shaders ទាំងអស់នៅក្នុងថតមួយ។

លំដាប់កូដ (Code order)
-----------------------

យើងស្នើឱ្យរៀបចំកូដ shader តាមរបៀបនេះ៖

.. code-block:: glsl

    01. shader type declaration
    02. render mode declaration
    03. // docstring

    04. uniforms
    05. constants
    06. varyings

    07. other functions
    08. vertex() function
    09. fragment() function
    10. light() function

យើងបានធ្វើឱ្យលំដាប់កាន់តែប្រសើរឡើង ដើម្បីធ្វើឱ្យវាងាយស្រួលក្នុងការអានកូដពីលើចុះក្រោម ដើម្បីជួយអ្នកអភិវឌ្ឍន៍ដែលអានកូដជាលើកដំបូងយល់ពីរបៀបដែលវាដំណើរការ និងដើម្បីចៀសវាងកំហុសដែលទាក់ទងនឹងលំដាប់នៃការប្រកាសអថេរ។

លំដាប់កូដនេះអនុវត្តតាមវិធានមូលដ្ឋានពីរ៖

1. ទិន្នន័យមេតា (Metadata) និងលក្ខណៈសម្បត្តិជាមុន បន្ទាប់មកគឺវិធីសាស្ត្រ (methods)។
2. "សាធារណៈ" (Public) មកមុន "ឯកជន" (Private)។ នៅក្នុងបរិបទនៃភាសា shader "សាធារណៈ" សំដៅលើអ្វីដែលងាយស្រួលកែតម្រូវដោយអ្នកប្រើប្រាស់ (uniforms)។

អថេរមូលដ្ឋាន (Local variables)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ប្រកាសអថេរមូលដ្ឋានឱ្យជិតបំផុតតាមដែលអាចធ្វើបានទៅនឹងការប្រើប្រាស់ដំបូងរបស់វា។ នេះធ្វើឱ្យវាកាន់តែងាយស្រួលក្នុងការតាមដានកូដ ដោយមិនចាំបាច់រំកិលច្រើនពេកដើម្បីរកកន្លែងដែលអថេរត្រូវបានប្រកាសឡើយ។
