.. _doc_shader_preprocessor:

Shader preprocessor
===================

ហេតុអ្វីត្រូវប្រើ shader preprocessor?
--------------------------------------

នៅក្នុងភាសាសរសេរកម្មវិធី *preprocessor* អនុញ្ញាតឱ្យផ្លាស់ប្តូរកូដមុនពេល
compiler អានវា។ មិនដូច compiler ទេ preprocessor មិនខ្វល់អំពី
ថាតើវាក្យសម្ព័ន្ធ (syntax) នៃកូដដែលបានដំណើរការជាមុននោះត្រឹមត្រូវឬអត់ឡើយ។ Preprocessor តែងតែ
អនុវត្តនូវអ្វីដែល *directives* ប្រាប់វាឱ្យធ្វើ។ Directive គឺជាសេចក្តីថ្លែងការណ៍មួយ
ដែលចាប់ផ្តើមដោយនិមិត្តសញ្ញា hash (``#``)។ វាមិនមែនជា *keyword* នៃភាសា shader
(ដូចជា ``if`` ឬ ``for``) ទេ ប៉ុន្តែជាប្រភេទ token ពិសេសមួយនៅក្នុងភាសា។

ដើម្បីជៀសវាងការសរសេរដដែលៗ និងធ្វើឱ្យការប្រើប្រាស់កូដឡើងវិញកាន់តែប្រសើរ អ្នកអាចប្រើ shader preprocessor
នៅក្នុង shaders ដែលផ្អែកលើអក្សរ (text-based shaders)។ វាក្យសម្ព័ន្ធគឺស្រដៀងនឹងអ្វីដែល GLSL shader
compilers ភាគច្រើនគាំទ្រ (ដែលស្រដៀងនឹង C/C++ preprocessor)។

.. note::

    Shader preprocessor មិនអាចប្រើបាននៅក្នុង :ref:`visual shaders <doc_visual_shaders>` ទេ។
    ប្រសិនបើអ្នកត្រូវការបញ្ចូលសេចក្តីថ្លែងការណ៍ preprocessor ទៅក្នុង visual shader អ្នកអាច
    បម្លែងវាទៅជា text-based shader ដោយប្រើជម្រើស **Convert to Shader** នៅក្នុង
    ម៉ឺនុយទម្លាក់ចុះនៃធនធាន VisualShader inspector។ ការបម្លែងនេះគឺជាប្រតិបត្តិការ
    តែមួយទិសប៉ុណ្ណោះ; text shaders មិនអាចបម្លែងត្រឡប់ទៅ visual shaders វិញបានទេ។

Directives
----------

វាក្យសម្ព័ន្ធទូទៅ (General syntax)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- Preprocessor directives មិនប្រើដង្កៀប (``{}``) ទេ ប៉ុន្តែអាចប្រើវង់ក្រចកបាន។
- Preprocessor directives **មិនត្រូវ** បញ្ចប់ដោយសញ្ញា semicolon (``;``) ឡើយ (លើកលែងតែ ``#define``
  ដែលវាត្រូវបានអនុញ្ញាត ប៉ុន្តែអាចមានគ្រោះថ្នាក់)។
- Preprocessor directives អាចលាតសន្ធឹងលើច្រើនបន្ទាត់ដោយបញ្ចប់បន្ទាត់នីមួយៗជាមួយនឹង
  សញ្ញា backslash (``\``)។ ការចុះបន្ទាត់ដំបូងដែល *គ្មាន* backslash នឹងបញ្ចប់
  សេចក្តីថ្លែងការណ៍ preprocessor។

#define
~~~~~~~

**វាក្យសម្ព័ន្ធ៖** ``#define <identifier> [replacement_code]``។

កំណត់ identifier បន្ទាប់ពី directive នោះជា macro ហើយជំនួសរាល់
ការកើតឡើងបន្តបន្ទាប់នៃវាជាមួយនឹងកូដជំនួសដែលបានផ្តល់ឱ្យនៅក្នុង shader។
ការជំនួសត្រូវបានអនុវត្តលើមូលដ្ឋាន "ពាក្យពេញ" (whole words) ដែលមានន័យថាគ្មានការជំនួសណាមួយត្រូវបាន
អនុវត្តទេ ប្រសិនបើ string នោះជាផ្នែកមួយនៃ string ផ្សេងទៀត (ដោយគ្មានដកឃ្លា ឬ
operators បំបែកវា)។

Defines ដែលមានការជំនួសក៏អាចមាន *arguments* មួយ ឬច្រើនផងដែរ ដែលបន្ទាប់មកអាច
ត្រូវបានបញ្ជូននៅពេលយោងទៅ define នោះ (ស្រដៀងនឹងការហៅអនុគមន៍)។

ប្រសិនបើកូដជំនួសមិនត្រូវបានកំណត់ទេ identifier អាចត្រូវបានប្រើតែជាមួយ
directives ``#ifdef`` ឬ ``#ifndef`` ប៉ុណ្ណោះ។

ប្រសិនបើនិមិត្តសញ្ញា *concatenation* (``##``) មានវត្តមាននៅក្នុងកូដជំនួស នោះ
វានឹងត្រូវបានដកចេញនៅពេលបញ្ចូល macro រួមជាមួយនឹងដកឃ្លាណាមួយដែលនៅជុំវិញ
វា ហើយភ្ជាប់ពាក្យ និង arguments ដែលនៅជុំវិញនោះទៅជា token ថ្មីមួយ។

.. code-block:: glsl

    uniform sampler2D material0;

    #define SAMPLE(N) vec4 tex##N = texture(material##N, UV)

    void fragment() {
        SAMPLE(0);
        ALBEDO = tex0.rgb;
    }

បើប្រៀបធៀបទៅនឹង constants (``const CONSTANT = value;``) នោះ ``#define`` អាចត្រូវបានប្រើ
នៅគ្រប់ទីកន្លែងនៅក្នុង shader (រួមទាំងនៅក្នុង uniform hints ផងដែរ)។
``#define`` ក៏អាចត្រូវបានប្រើដើម្បីបញ្ចូលកូដ shader តាមអំពើចិត្តនៅទីតាំងណាមួយ
ខណៈពេលដែល constants មិនអាចធ្វើបែបនោះបានទេ។

.. code-block:: glsl

    shader_type spatial;

    // Notice the lack of semicolon at the end of the line, as the replacement text
    // shouldn't insert a semicolon on its own.
    // If the directive ends with a semicolon, the semicolon is inserted in every usage
    // of the directive, even when this causes a syntax error.
    #define USE_MY_COLOR
    #define MY_COLOR vec3(1, 0, 0)

    // Replacement with arguments.
    // All arguments are required (no default values can be provided).
    #define BRIGHTEN_COLOR(r, g, b) vec3(r + 0.5, g + 0.5, b + 0.5)

    // Multiline replacement using backslashes for continuation:
    #define SAMPLE(param1, param2, param3, param4) long_function_call( \
            param1, \
            param2, \
            param3, \
            param4 \
    )

    void fragment() {
    #ifdef USE_MY_COLOR
        ALBEDO = MY_COLOR;
    #endif
    }


ការកំណត់ ``#define`` សម្រាប់ identifier ដែលត្រូវបានកំណត់រួចហើយ នឹងបណ្តាលឱ្យមាន
កំហុស (error)។ ដើម្បីការពារបញ្ហានេះ សូមប្រើ ``#undef <identifier>``។

#undef
~~~~~~

**វាក្យសម្ព័ន្ធ៖** ``#undef identifier``

Directive ``#undef`` អាចត្រូវបានប្រើដើម្បីបោះបង់ directive ``#define`` ដែលបានកំណត់ពីមុន៖

.. code-block:: glsl

    #define MY_COLOR vec3(1, 0, 0)

    vec3 get_red_color() {
        return MY_COLOR;
    }

    #undef MY_COLOR
    #define MY_COLOR vec3(0, 1, 0)

    vec3 get_green_color() {
        return MY_COLOR;
    }

    // Like in most preprocessors, undefining a define that was not previously defined is allowed
    // (and won't print any warning or error).
    #undef THIS_DOES_NOT_EXIST

ដោយគ្មាន ``#undef`` នៅក្នុងឧទាហរណ៍ខាងលើ វានឹងមានកំហុសការកំណត់ macro ឡើងវិញ (macro redefinition error)។

#if
~~~

**វាក្យសម្ព័ន្ធ៖** ``#if <condition>``

Directive ``#if`` ពិនិត្យមើលថាតើ ``condition`` ដែលបានបញ្ជូននោះពិតឬអត់។ ប្រសិនបើវាវាយតម្លៃ
ទៅជាតម្លៃមិនមែនសូន្យ (non-zero) ប្លុកកូដត្រូវបានរួមបញ្ចូល បើមិនដូច្នោះទេវាត្រូវបានរំលង។

ដើម្បីវាយតម្លៃបានត្រឹមត្រូវ លក្ខខណ្ឌត្រូវតែជាកន្សោមដែលផ្តល់លទ្ធផលជា
floating-point, integer ឬ boolean សាមញ្ញ។ អាចមានប្លុកលក្ខខណ្ឌច្រើន
ដែលភ្ជាប់ដោយ operators ``&&`` (AND) ឬ ``||`` (OR)។ វាអាចត្រូវបានបន្ត
ដោយប្លុក ``#else`` ប៉ុន្តែ **ត្រូវតែ** បញ្ចប់ដោយ directive ``#endif``។

.. code-block:: glsl

    #define VAR 3
    #define USE_LIGHT 0 // Evaluates to `false`.
    #define USE_COLOR 1 // Evaluates to `true`.

    #if VAR == 3 && (USE_LIGHT || USE_COLOR)
    // Condition is `true`. Include this portion in the final shader.
    #endif

ដោយប្រើ *preprocessor function* ``defined()`` អ្នកអាចពិនិត្យមើលថាតើ
identifier ដែលបានបញ្ជូននោះត្រូវបានកំណត់ដោយ ``#define`` ដែលដាក់នៅខាងលើ directive នោះឬអត់។ នេះ
មានប្រយោជន៍សម្រាប់ការបង្កើតកំណែ shader ច្រើននៅក្នុងឯកសារតែមួយ។ វាអាច
ត្រូវបានបន្តដោយប្លុក ``#else`` ប៉ុន្តែត្រូវតែបញ្ចប់ដោយ directive ``#endif``។

លទ្ធផលនៃអនុគមន៍ ``defined()`` អាចត្រូវបានបដិសេធដោយប្រើនិមិត្តសញ្ញា ``!`` (boolean NOT)
នៅខាងមុខវា។ នេះអាចត្រូវបានប្រើដើម្បីពិនិត្យមើលថាតើ define មួយ *មិន* ត្រូវបានកំណត់ឬអត់។

.. code-block:: glsl

    #define USE_LIGHT
    #define USE_COLOR

    // Correct syntax:
    #if defined(USE_LIGHT) || defined(USE_COLOR) || !defined(USE_REFRACTION)
    // Condition is `true`. Include this portion in the final shader.
    #endif

សូមប្រុងប្រយ័ត្ន ព្រោះ ``defined()`` ត្រូវតែរុំ identifier តែមួយគត់នៅក្នុងវង់ក្រចក មិនត្រូវលើសពីមួយឡើយ៖

.. code-block:: glsl

    // Incorrect syntax (parentheses are not placed where they should be):
    #if defined(USE_LIGHT || USE_COLOR || !USE_REFRACTION)
    // This will cause an error or not behave as expected.
    #endif

.. tip::

    នៅក្នុង shader editor មែកធាង preprocessor ដែលវាយតម្លៃទៅជា ``false`` (ហើយ
    ដូច្នេះត្រូវបានដកចេញពី shader ដែលបាន compile ចុងក្រោយ) នឹងបង្ហាញជាពណ៌ប្រផេះ
    ស្រអាប់។ នេះមិនអនុវត្តចំពោះសេចក្តីថ្លែងការណ៍ ``if`` នៅពេល runtime ទេ។

**#if preprocessor ធៀបនឹងសេចក្តីថ្លែងការណ៍ if៖ ចំណុចគួរប្រយ័ត្នអំពីដំណើរការ**

:ref:`ភាសា shading <doc_shading_language>` គាំទ្រសេចក្តីថ្លែងការណ៍ ``if`` នៅពេល runtime៖

.. code-block:: glsl

    uniform bool USE_LIGHT = true;

    if (USE_LIGHT) {
        // This part is included in the compiled shader, and always run.
    } else {
        // This part is included in the compiled shader, but never run.
    }

ប្រសិនបើ uniform មិនដែលត្រូវបានផ្លាស់ប្តូរទេ វាមានឥរិយាបថដូចគ្នាបេះបិទទៅនឹងការប្រើប្រាស់
សេចក្តីថ្លែងការណ៍ preprocessor ``#if`` ខាងក្រោម៖

.. code-block:: glsl

    #define USE_LIGHT

    #if defined(USE_LIGHT)
    // This part is included in the compiled shader, and always run.
    #else
    // This part is *not* included in the compiled shader (and therefore never run).
    #endif

ទោះជាយ៉ាងណាក៏ដោយ ទម្រង់ ``#if`` អាចលឿនជាងនៅក្នុងសេណារីយ៉ូមួយចំនួន។ នេះគឺដោយសារតែ
រាល់ runtime branches នៅក្នុង shader នៅតែត្រូវបាន compile ហើយអថេរនៅក្នុង
branches ទាំងនោះអាចនៅតែប្រើប្រាស់ទំហំ register ដដែល ទោះបីជាពួកវាមិនដែលដំណើរការក្នុង
ការអនុវត្តជាក់ស្តែងក៏ដោយ។

GPU ទំនើបៗមាន `ប្រសិទ្ធភាពខ្ពស់ <https://medium.com/@jasonbooth_86226/branching-on-a-gpu-18bfc83694f2>`__
ក្នុងការអនុវត្ត "static" branching។ "Static" branching សំដៅទៅលើសេចក្តីថ្លែងការណ៍ ``if`` ដែល
ភីកសែល/vertices *ទាំងអស់* វាយតម្លៃទៅជាលទ្ធផលដូចគ្នានៅក្នុងការហៅ shader ជាក់លាក់មួយ។ ទោះជាយ៉ាងណាក៏ដោយ
ចំនួនដ៏ច្រើននៃ :abbr:`VGPRs (Vector General-Purpose Register)` (ដែលអាចបណ្តាលមកពី
ការមាន branches ច្រើនពេក) នៅតែអាចធ្វើឱ្យការដំណើរការ shader យឺតយ៉ាវយ៉ាងខ្លាំង។

#elif
~~~~~

Directive ``#elif`` តំណាងឱ្យ "else if" ហើយពិនិត្យលក្ខខណ្ឌដែលបានបញ្ជូន ប្រសិនបើ
``#if`` ខាងលើបានវាយតម្លៃទៅជា ``false``។ ``#elif`` អាចប្រើបានតែនៅក្នុង
ប្លុក ``#if`` ប៉ុណ្ណោះ។ អ្នកអាចប្រើសេចក្តីថ្លែងការណ៍ ``#elif`` ច្រើនបន្ទាប់ពីសេចក្តីថ្លែងការណ៍ ``#if``។

.. code-block:: glsl

    #define VAR 2

    #if VAR == 0
    // Not included.
    #elif VAR == 1
    // Not included.
    #elif VAR == 2
    // Condition is `true`. Include this portion in the final shader.
    #else
    // Not included.
    #endif

ដូចគ្នានឹង ``#if`` ដែរ អនុគមន៍ preprocessor ``defined()`` អាចត្រូវបានប្រើប្រាស់៖

.. code-block:: glsl

    #define SHADOW_QUALITY_MEDIUM

    #if defined(SHADOW_QUALITY_HIGH)
    // High shadow quality.
    #elif defined(SHADOW_QUALITY_MEDIUM)
    // Medium shadow quality.
    #else
    // Low shadow quality.
    #endif

#ifdef
~~~~~~

**វាក្យសម្ព័ន្ធ៖** ``#ifdef <identifier>``

នេះគឺជាទម្រង់ខ្លីសម្រាប់ ``#if defined(...)``។ ពិនិត្យមើលថាតើ
identifier ដែលបានបញ្ជូនត្រូវបានកំណត់ដោយ ``#define`` ដែលដាក់នៅខាងលើ directive នោះឬអត់។ នេះមានប្រយោជន៍
សម្រាប់ការបង្កើតកំណែ shader ច្រើននៅក្នុងឯកសារតែមួយ។ វាអាចត្រូវបានបន្តដោយ
ប្លុក ``#else`` ប៉ុន្តែត្រូវតែបញ្ចប់ដោយ directive ``#endif``។

.. code-block:: glsl

    #define USE_LIGHT

    #ifdef USE_LIGHT
    // USE_LIGHT is defined. Include this portion in the final shader.
    #endif

Preprocessor *មិន* គាំទ្រ ``#elifdef`` ជាផ្លូវកាត់សម្រាប់ ``#elif defined(...)`` ទេ។
ជំនួសវិញ សូមប្រើស៊េរីនៃ ``#ifdef`` និង ``#else`` ខាងក្រោម នៅពេលអ្នកត្រូវការ
ច្រើនជាងពីរ branches៖

.. code-block:: glsl

    #define SHADOW_QUALITY_MEDIUM

    #ifdef SHADOW_QUALITY_HIGH
    // High shadow quality.
    #else
    #ifdef SHADOW_QUALITY_MEDIUM
    // Medium shadow quality.
    #else
    // Low shadow quality.
    #endif // This ends `SHADOW_QUALITY_MEDIUM`'s branch.
    #endif // This ends `SHADOW_QUALITY_HIGH`'s branch.

#ifndef
~~~~~~~

**វាក្យសម្ព័ន្ធ៖** ``#ifndef <identifier>``

នេះគឺជាទម្រង់ខ្លីសម្រាប់ ``#if !defined(...)``។ ស្រដៀងនឹង ``#ifdef`` ប៉ុន្តែពិនិត្យ
ថាតើ identifier ដែលបានបញ្ជូន **មិន** ត្រូវបានកំណត់ដោយ ``#define`` មុន directive នោះឬអត់។

នេះគឺផ្ទុយស្រឡះពី ``#ifdef``; វានឹងត្រូវគ្នាជានិច្ចនៅក្នុងស្ថានភាព
ដែល ``#ifdef`` មិនដែលត្រូវគ្នា ហើយផ្ទុយមកវិញ។

.. code-block:: glsl

    #define USE_LIGHT

    #ifndef USE_LIGHT
    // Evaluates to `false`. This portion won't be included in the final shader.
    #endif

    #ifndef USE_COLOR
    // Evaluates to `true`. This portion will be included in the final shader.
    #endif

#else
~~~~~

**វាក្យសម្ព័ន្ធ៖** ``#else``

កំណត់ប្លុកជម្រើសដែលត្រូវបានរួមបញ្ចូលនៅពេលដែល directive ``#if``,
``#elif``, ``#ifdef`` ឬ ``#ifndef`` ដែលបានកំណត់ពីមុនវាយតម្លៃទៅជា false។

.. code-block:: glsl

    shader_type spatial;

    #define MY_COLOR vec3(1.0, 0, 0)

    void fragment() {
    #ifdef MY_COLOR
        ALBEDO = MY_COLOR;
    #else
        ALBEDO = vec3(0, 0, 1.0);
    #endif
    }

#endif
~~~~~~

**វាក្យសម្ព័ន្ធ៖** ``#endif``

ប្រើជាឧបករណ៍បញ្ចប់សម្រាប់ directives ``#if``, ``#ifdef``, ``#ifndef`` ឬ ``#else`` ដែលនៅបន្តបន្ទាប់។

#error
~~~~~~

**វាក្យសម្ព័ន្ធ៖** ``#error <message>``

Directive ``#error`` បង្ខំឱ្យ preprocessor បញ្ចេញកំហុស (error) ជាមួយនឹងសារជម្រើស។
ឧទាហរណ៍ វាមានប្រយោជន៍នៅពេលប្រើនៅក្នុងប្លុក ``#if`` ដើម្បីផ្តល់នូវដែនកំណត់តឹងរ៉ឹងនៃ
តម្លៃដែលបានកំណត់។

.. code-block:: glsl

    #define MAX_LOD 3
    #define LOD 4

    #if LOD > MAX_LOD
    #error LOD exceeds MAX_LOD
    #endif

#include
~~~~~~~~

**វាក្យសម្ព័ន្ធ៖** ``#include "path"``

Directive ``#include`` រួមបញ្ចូលខ្លឹមសារ *ទាំងមូល* នៃឯកសារ shader include
នៅក្នុង shader។ ``"path"`` អាចជាផ្លូវដាច់ខាត ``res://`` ឬផ្លូវធៀបទៅនឹង
ឯកសារ shader បច្ចុប្បន្ន។ ផ្លូវធៀបត្រូវបានអនុញ្ញាតតែនៅក្នុង shaders ដែលត្រូវបាន
រក្សាទុកជាឯកសារ ``.gdshader`` ឬ ``.gdshaderinc`` ប៉ុណ្ណោះ ខណៈពេលដែលផ្លូវដាច់ខាតអាច
ត្រូវបានប្រើនៅក្នុង shaders ដែលត្រូវបានបង្កប់ក្នុងឯកសារ scene/resource។

អ្នកអាចបង្កើត shader includes ថ្មីដោយប្រើជម្រើសម៉ឺនុយ **File > Create Shader Include**
នៃ shader editor ឬដោយបង្កើតធនធាន :ref:`ShaderInclude<class_ShaderInclude>` ថ្មី
នៅក្នុង FileSystem dock។

Shader includes អាចត្រូវបានបញ្ចូលពីក្នុង shader ណាមួយ ឬ shader include ផ្សេងទៀត នៅ
ចំណុចណាមួយក្នុងឯកសារ។

នៅពេលរួមបញ្ចូល shader includes នៅក្នុង global scope នៃ shader វាត្រូវបានណែនាំ
ឱ្យធ្វើដូចនេះបន្ទាប់ពីសេចក្តីថ្លែងការណ៍ ``shader_type`` ដំបូង។

អ្នកក៏អាចរួមបញ្ចូល shader includes ពីក្នុងតួនៃអនុគមន៍មួយផងដែរ។ សូមចំណាំថា
shader editor ទំនងជានឹងរាយការណ៍កំហុសសម្រាប់កូដ shader include របស់អ្នក ព្រោះវា
ប្រហែលជាមិនត្រឹមត្រូវនៅខាងក្រៅបរិបទដែលវាត្រូវបានសរសេរសម្រាប់នោះទេ។ អ្នកអាចជ្រើសរើស
មិនអើពើកំហុសទាំងនេះ (shader នឹងនៅតែ compile បានល្អ) ឬអ្នកអាចរុំ include
នៅក្នុងប្លុក ``#ifdef`` ដែលពិនិត្យរក define ពី shader របស់អ្នក។

``#include`` មានប្រយោជន៍សម្រាប់ការបង្កើតបណ្ណាល័យនៃអនុគមន៍ជំនួយ (ឬ macros)
និងកាត់បន្ថយការចម្លងកូដ។ នៅពេលប្រើ ``#include`` សូមប្រុងប្រយ័ត្នចំពោះការជាន់ឈ្មោះគ្នា (naming collisions)
ព្រោះការកំណត់អនុគមន៍ ឬ macros ឡើងវិញមិនត្រូវបានអនុញ្ញាតទេ។

``#include`` ស្ថិតនៅក្រោមការរឹតត្បិតមួយចំនួន៖

- មានតែធនធាន shader include (ដែលបញ្ចប់ដោយ ``.gdshaderinc``) ប៉ុណ្ណោះដែលអាចត្រូវបានរួមបញ្ចូល។
  ឯកសារ ``.gdshader`` មិនអាចត្រូវបានរួមបញ្ចូលដោយ shader ផ្សេងទៀតទេ ប៉ុន្តែឯកសារ
  ``.gdshaderinc`` អាចរួមបញ្ចូលឯកសារ ``.gdshaderinc`` ផ្សេងទៀតបាន។
- ភាពអាស្រ័យជារង្វង់ (Cyclic dependencies) **មិន** ត្រូវបានអនុញ្ញាតទេ ហើយនឹងបណ្តាលឱ្យមានកំហុស។
- ដើម្បីជៀសវាងការហៅឡើងវិញគ្មានទីបញ្ចប់ (infinite recursion) ជម្រៅនៃ include ត្រូវបានកំណត់ត្រឹម 25 ជំហាន។

ឧទាហរណ៍ឯកសារ shader include៖

.. code-block:: glsl

    // fancy_color.gdshaderinc

    // While technically allowed, there is usually no `shader_type` declaration in include files.

    vec3 get_fancy_color() {
        return vec3(0.3, 0.6, 0.9);
    }

ឧទាហរណ៍ shader គោល (ដោយប្រើឯកសារ include ដែលយើងបានបង្កើតខាងលើ)៖

.. code-block:: glsl

    // material.gdshader

    shader_type spatial;

    #include "res://fancy_color.gdshaderinc"

    void fragment() {
        // No error, as we've included a definition for `get_fancy_color()` via the shader include.
        COLOR = get_fancy_color();
    }

#pragma
~~~~~~~

**វាក្យសម្ព័ន្ធ៖** ``#pragma value``

Directive ``#pragma`` ផ្តល់ព័ត៌មានបន្ថែមទៅឱ្យ preprocessor ឬ compiler។

បច្ចុប្បន្ន វាអាចមានតម្លៃតែមួយគត់៖ ``disable_preprocessor``។ ប្រសិនបើអ្នកមិនត្រូវការ
preprocessor ទេ សូមប្រើ directive នោះដើម្បីបង្កើនល្បឿនការ compile shader ដោយដកចេញ
ជំហាន preprocessor។

.. code-block:: glsl

    #pragma disable_preprocessor

    #if USE_LIGHT
    // This causes a shader compilation error, as the `#if USE_LIGHT` and `#endif`
    // are included as-is in the final shader code.
    #endif

Defines ភ្ជាប់មកជាមួយ (Built-in defines)
----------------------------------------

Renderer បច្ចុប្បន្ន
~~~~~~~~~~~~~~~~~~~~

ចាប់តាំងពី Godot 4.4 មក អ្នកអាចពិនិត្យមើលថាតើ renderer ណាមួយកំពុងត្រូវបានប្រើប្រាស់ជាមួយនឹង
defines ភ្ជាប់មកជាមួយ ``CURRENT_RENDERER``, ``RENDERER_COMPATIBILITY``, ``RENDERER_MOBILE``,
និង ``RENDERER_FORWARD_PLUS``៖

- ``CURRENT_RENDERER`` ត្រូវបានកំណត់ជា ``0``, ``1``, ឬ ``2`` អាស្រ័យលើ
  renderer បច្ចុប្បន្ន។
- ``RENDERER_COMPATIBILITY`` តែងតែជា ``0``។
- ``RENDERER_MOBILE`` តែងតែជា ``1``។
- ``RENDERER_FORWARD_PLUS`` តែងតែជា ``2``។

ជាឧទាហរណ៍ shader នេះកំណត់ ``ALBEDO`` ទៅជាពណ៌ផ្សេងគ្នានៅក្នុង renderer នីមួយៗ៖

.. code-block:: glsl

    shader_type spatial;

    void fragment() {
    #if CURRENT_RENDERER == RENDERER_COMPATIBILITY
        ALBEDO = vec3(0.0, 0.0, 1.0);
    #elif CURRENT_RENDERER == RENDERER_MOBILE
        ALBEDO = vec3(1.0, 0.0, 0.0);
    #else // CURRENT_RENDERER == RENDERER_FORWARD_PLUS
        ALBEDO = vec3(0.0, 1.0, 0.0);
    #endif
    }
