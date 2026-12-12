.. _doc_handling_compatibility_breakages:

ការដោះស្រាយការប៉ះពាល់ភាពឆបគ្នា (Compatibility breakages)
==========================================================

.. TODO: Elaborate on types of compatibility and procedure.

ដូច្នេះ អ្នកបានបន្ថែមប៉ារ៉ាម៉ែត្រថ្មីទៅកាន់ method មួយ ផ្លាស់ប្តូរប្រភេទត្រឡប់ (return type)
ផ្លាស់ប្តូរប្រភេទនៃប៉ារ៉ាម៉ែត្រ ឬផ្លាស់ប្តូរតម្លៃលំនាំដើមរបស់វា
ហើយឥឡូវនេះការធ្វើតេស្តស្វ័យប្រវត្តិកំពុងរាយការណ៍អំពីការប៉ះពាល់ភាពឆបគ្នាមែនទេ?

ការធ្វើឱ្យប៉ះពាល់ដល់ភាពឆបគ្នាគួរតែត្រូវបានជៀសវាង ប៉ុន្តែនៅពេលដែលចាំបាច់ មានប្រព័ន្ធដែលបានរៀបចំទុកជាស្រេច
ដើម្បីដោះស្រាយបញ្ហានេះតាមរបៀបដែលធ្វើឱ្យការផ្លាស់ប្តូរប្រព្រឹត្តទៅដោយរលូនតាមដែលអាចធ្វើទៅបាន។

ឧទាហរណ៍ជាក់ស្តែង
-----------------

.. TODO: Add example that showcases more details like original default arguments etc.

ការផ្លាស់ប្តូរទាំងនេះត្រូវបានដកស្រង់ចេញពី `pull request #88047 <https://github.com/godotengine/godot/pull/88047>`_ ដែលបានបន្ថែម
ជម្រើស pathing ថ្មីទៅកាន់ ``AStarGrid2D`` និងថ្នាក់ AStar ផ្សេងទៀត។
ក្នុងចំណោមការផ្លាស់ប្តូរផ្សេងៗ methods ទាំងនេះត្រូវបានកែប្រែនៅក្នុង ``core/math/a_star_grid_2d.h``៖

.. code-block:: cpp

    Vector<Vector2> get_point_path(const Vector2i &p_from, const Vector2i &p_to);
    TypedArray<Vector2i> get_id_path(const Vector2i &p_from, const Vector2i &p_to);

ទៅជា៖

.. code-block:: cpp

    Vector<Vector2> get_point_path(const Vector2i &p_from, const Vector2i &p_to, bool p_allow_partial_path = false);
    TypedArray<Vector2i> get_id_path(const Vector2i &p_from, const Vector2i &p_to, bool p_allow_partial_path = false);

នេះមានន័យថាត្រូវបន្ថែម compatibility method bindings ថ្មីទៅក្នុងឯកសារ ដែលគួរតែស្ថិតនៅក្នុងផ្នែក ``protected`` នៃ
កូដ ជាធម្មតាដាក់នៅជាប់នឹង ``_bind_methods()``៖

.. code-block:: cpp

    #ifndef DISABLE_DEPRECATED
        TypedArray<Vector2i> _get_id_path_bind_compat_88047(const Vector2i &p_from, const Vector2i &p_to);
        Vector<Vector2> _get_point_path_bind_compat_88047(const Vector2i &p_from, const Vector2i &p_to);
        static void _bind_compatibility_methods();
    #endif

ពួកវាគួរតែចាប់ផ្តើមដោយ ``_`` ដើម្បីបង្ហាញថាពួកវាជា internal ហើយបញ្ចប់ដោយ ``_bind_compat_`` បន្តដោយលេខ PR
ដែលបានណែនាំការផ្លាស់ប្តូរ (``88047`` ក្នុងឧទាហរណ៍នេះ)។ compatibility methods ទាំងនេះត្រូវអនុវត្តនៅក្នុងឯកសារដាច់ដោយឡែកមួយ
ដូចជា ``core/math/a_star_grid_2d.compat.inc`` ក្នុងករណីនេះ៖

.. code-block:: cpp
    :caption: core/math/a_star_grid_2d.compat.inc

    /**************************************************************************/
    /*  a_star_grid_2d.compat.inc                                             */
    /**************************************************************************/
    /*                         This file is part of:                          */
    /*                             GODOT ENGINE                               */
    /*                        https://godotengine.org                         */
    /**************************************************************************/
    /* Copyright (c) 2014-present Godot Engine contributors (see AUTHORS.md). */
    /* Copyright (c) 2007-2014 Juan Linietsky, Ariel Manzur.                  */
    /*                                                                        */
    /* Permission is hereby granted, free of charge, to any person obtaining  */
    /* a copy of this software and associated documentation files (the        */
    /* "Software"), to deal in the Software without restriction, including    */
    /* without limitation the rights to use, copy, modify, merge, publish,    */
    /* distribute, sublicense, and/or sell copies of the Software, and to     */
    /* permit persons to whom the Software is furnished to do so, subject to  */
    /* the following conditions:                                              */
    /*                                                                        */
    /* The above copyright notice and this permission notice shall be         */
    /* included in all copies or substantial portions of the Software.        */
    /*                                                                        */
    /* THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,        */
    /* EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF     */
    /* MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. */
    /* IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY   */
    /* CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT,   */
    /* TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE      */
    /* SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.                 */
    /**************************************************************************/

    #ifndef DISABLE_DEPRECATED

    #include "core/variant/typed_array.h"

    TypedArray<Vector2i> AStarGrid2D::_get_id_path_bind_compat_88047(const Vector2i &p_from_id, const Vector2i &p_to_id) {
        return get_id_path(p_from_id, p_to_id, false);
    }

    Vector<Vector2> AStarGrid2D::_get_point_path_bind_compat_88047(const Vector2i &p_from_id, const Vector2i &p_to_id) {
        return get_point_path(p_from_id, p_to_id, false);
    }

    void AStarGrid2D::_bind_compatibility_methods() {
        ClassDB::bind_compatibility_method(D_METHOD("get_id_path", "from_id", "to_id"), &AStarGrid2D::_get_id_path_bind_compat_88047);
        ClassDB::bind_compatibility_method(D_METHOD("get_point_path", "from_id", "to_id"), &AStarGrid2D::_get_point_path_bind_compat_88047);
    }

    #endif // DISABLE_DEPRECATED

លើកលែងតែការផ្លាស់ប្តូរភាពឆបគ្នាមានភាពស្មុគស្មាញ compatibility method គួរតែហៅ method ដែលបានកែប្រែដោយផ្ទាល់
ជំនួសឱ្យការចម្លង method នោះឡើងវិញ។ សូមប្រាកដថាត្រូវផ្គូផ្គងអាគុយម៉ង់លំនាំដើមសម្រាប់ method នោះ (ក្នុងឧទាហរណ៍ខាងលើ គឺ ``false``)។

ឯកសារនេះគួរតែត្រូវបានដាក់នៅជាប់នឹងឯកសារដើមជានិច្ច ហើយមាន ``.compat.inc`` នៅខាងចុងជំនួសឱ្យ ``.cpp`` ឬ ``.h``។
បន្ទាប់មក វាគួរតែត្រូវបានបញ្ចូល (included) នៅក្នុងឯកសារ ``.cpp`` ដែលយើងកំពុងបន្ថែម compatibility methods ទៅឱ្យ ដូចជា ``core/math/a_star_grid_2d.cpp``៖

.. code-block:: cpp
    :caption: core/math/a_star_grid_2d.cpp

    #include "a_star_grid_2d.h"
    #include "a_star_grid_2d.compat.inc"

    #include "core/variant/typed_array.h"

ជាចុងក្រោយ ការផ្លាស់ប្តូរ GDExtension API ត្រូវតែត្រូវបានកត់ត្រាទុក។ ដើម្បីធ្វើដូចនេះ ដំបូងសូមចងក្រង Godot នៅលើមែកធាង ``master`` ហើយ
បន្ទាប់មកដំណើរការវាជាមួយទង់ ``--dump-extension-api``៖

.. code-block:: shell

    git switch master
    scons
    godot --dump-extension-api

វានឹងបង្កើតឯកសារមួយឈ្មោះ ``extension_api.json`` នៅក្នុងថតបច្ចុប្បន្នរបស់អ្នក។ ប្តូរទៅកាន់ feature branch របស់អ្នក ចងក្រង Godot ឡើងវិញ
ហើយបន្ទាប់មកដំណើរការវាជាមួយទង់ ``--validate-extension-api`` បន្តដោយទីតាំងទៅកាន់ឯកសារ ``extension_api.json`` ដែលអ្នកទើបតែបានបង្កើត៖

.. code-block:: shell

    git switch my-feature-branch
    scons
    godot --validate-extension-api /path/to/extension_api.json

វានឹងបង្កើតបន្ទាត់មួយចំនួនដែលចាប់ផ្តើមដោយ ``Validate extension JSON`` ដូចខាងក្រោម៖

.. code-block:: text

    Validate extension JSON: Error: Field 'classes/AStar2D/methods/get_id_path/arguments': size changed value in new API, from 2 to 3.
    Validate extension JSON: Error: Field 'classes/AStar2D/methods/get_point_path/arguments': size changed value in new API, from 2 to 3.
    Validate extension JSON: Error: Field 'classes/AStar3D/methods/get_id_path/arguments': size changed value in new API, from 2 to 3.
    Validate extension JSON: Error: Field 'classes/AStar3D/methods/get_point_path/arguments': size changed value in new API, from 2 to 3.
    Validate extension JSON: Error: Field 'classes/AStarGrid2D/methods/get_id_path/arguments': size changed value in new API, from 2 to 3.
    Validate extension JSON: Error: Field 'classes/AStarGrid2D/methods/get_point_path/arguments': size changed value in new API, from 2 to 3.

.. attention::

    ប្រសិនបើអ្នកទទួលបានកំហុស ``Hash changed`` សម្រាប់ method មួយ វាមានន័យថា compatibility binding បាត់ ឬមិនត្រឹមត្រូវ។
    បន្ទាត់បែបនេះមិនគួរត្រូវបានបន្ថែមទៅក្នុងឯកសារ validation ទេ ប៉ុន្តែត្រូវជួសជុលដោយភ្ជាប់ compatibility method ឱ្យបានត្រឹមត្រូវ។
    សូមប្រាកដថាត្រូវពិនិត្យមើលចំណុចខាងក្រោមឡើងវិញ៖

    - សម្រាប់ compatibility method (មួយដែលមានឈ្មោះបញ្ចប់ដោយលេខ PR) ប្រភេទអាគុយម៉ង់ ឈ្មោះ និងតម្លៃ
      លំនាំដើមត្រូវតែដូចគ្នាបេះបិទនឹងកំណែនៃ method មុនពេលការផ្លាស់ប្តូររបស់អ្នក។
    - នៅក្នុង ``_bind_compatibility_methods()`` ឈ្មោះអាគុយម៉ង់ដែលបានផ្តល់ទៅឱ្យម៉ាក្រូ ``D_METHOD()`` នៅក្នុង ``ClassDB::bind_compatibility_method()``
      ត្រូវតែដូចគ្នាបេះបិទនឹងឈ្មោះពីការហៅ ``ClassDB::bind_method()`` សម្រាប់ method ដើម។

បន្ថែមបន្ទាត់ទាំងនេះ បន្តដោយមតិយោបល់ពន្យល់ពីអ្វីដែលជាការផ្លាស់ប្តូរ API និងសកម្មភាពដែលបានធ្វើដើម្បីការពារការប៉ះពាល់
ទៅក្នុងឯកសារ validation ដែលដាក់ឈ្មោះតាម GitHub pull request ID ហើយដាក់នៅក្នុងថតនៃកំណែ Godot ដែលវានឹងធ្វើឱ្យប៉ះពាល់ភាពឆបគ្នា។

ដោយសារឧទាហរណ៍នេះគឺសម្រាប់ PR #88047 ឈ្មោះឯកសាររបស់វានឹងជា ``GH-88047.txt`` ហើយដោយសារវាត្រូវបានធ្វើឡើងក្នុងអំឡុងពេល
ការអភិវឌ្ឍ 4.3 (ដូច្នេះផ្លាស់ប្តូរពី 4.2) ឯកសារនឹងស្ថិតនៅក្នុងថត ``misc/extension_api_validation/4.2-stable/``។

សូមមើលខាងក្រោមសម្រាប់ឧទាហរណ៍ពេញលេញនៃឯកសារបែបនេះសម្រាប់ PR នេះ៖

.. code-block:: text
    :caption: misc/extension_api_validation/4.2-stable/GH-88047.txt

    Validate extension JSON: Error: Field 'classes/AStar2D/methods/get_id_path/arguments': size changed value in new API, from 2 to 3.
    Validate extension JSON: Error: Field 'classes/AStar2D/methods/get_point_path/arguments': size changed value in new API, from 2 to 3.
    Validate extension JSON: Error: Field 'classes/AStar3D/methods/get_id_path/arguments': size changed value in new API, from 2 to 3.
    Validate extension JSON: Error: Field 'classes/AStar3D/methods/get_point_path/arguments': size changed value in new API, from 2 to 3.
    Validate extension JSON: Error: Field 'classes/AStarGrid2D/methods/get_id_path/arguments': size changed value in new API, from 2 to 3.
    Validate extension JSON: Error: Field 'classes/AStarGrid2D/methods/get_point_path/arguments': size changed value in new API, from 2 to 3.

    Added optional "allow_partial_path" argument to get_id_path and get_point_path methods in AStar classes.
    Compatibility methods registered.

ប៉ុណ្ណឹងឯង! អ្នកប្រហែលជាជួបប្រទះករណីស្មុគស្មាញជាងនេះបន្តិច ដូចជាការរៀបចំអាគុយម៉ង់ឡើងវិញ
ការផ្លាស់ប្តូរប្រភេទត្រឡប់ ។ល។ ប៉ុន្តែអត្ថបទនេះគ្របដណ្តប់លើមូលដ្ឋានគ្រឹះអំពីរបៀបប្រើប្រាស់ប្រព័ន្ធនេះ។

សម្រាប់ព័ត៌មានបន្ថែម សូមមើល `pull request #76446 <https://github.com/godotengine/godot/pull/76446>`_។
