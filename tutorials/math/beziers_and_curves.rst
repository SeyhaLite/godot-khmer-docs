.. _doc_beziers_and_curves:

ខ្សែកោង Bezier ខ្សែកោង និងផ្លូវ
=================================

ខ្សែកោង Bezier គឺជាការប៉ាន់ស្មានតាមគណិតវិទ្យានៃរាងធរណីមាត្រធម្មជាតិ។ យើងប្រើពួកវាដើម្បីតំណាងឱ្យខ្សែកោងមួយដោយប្រើព័ត៌មានតិចតួចបំផុត និងមានភាពបត់បែនខ្ពស់។

មិនដូចគោលគំនិតគណិតវិទ្យាអរូបីដទៃទៀតទេ ខ្សែកោង Bezier ត្រូវបានបង្កើតឡើងសម្រាប់ការរចនាឧស្សាហកម្ម។ ពួកវាគឺជាឧបករណ៍ដ៏ពេញនិយមមួយនៅក្នុងឧស្សាហកម្មកម្មវិធីក្រាហ្វិក។

ពួកវាពឹងផ្អែកលើ :ref:`interpolation<doc_interpolation>` ដែលយើងបានឃើញក្នុងអត្ថបទមុន ដោយរួមបញ្ចូលជំហានជាច្រើនដើម្បីបង្កើតខ្សែកោងរលូន។ ដើម្បីយល់កាន់តែច្បាស់ពីរបៀបដែលខ្សែកោង Bezier ដំណើរការ ចូរយើងចាប់ផ្តើមពីទម្រង់សាមញ្ញបំផុតរបស់វាគឺ៖ Quadratic Bezier។

Quadratic Bezier
----------------

យកចំណុចចំនួនបី ដែលជាចំនួនអប្បបរមាដែលត្រូវការដើម្បីឱ្យ Quadratic Bezier ដំណើរការ៖

.. image:: img/bezier_quadratic_points.png

ដើម្បីគូរខ្សែកោងរវាងចំណុចទាំងនោះ ជាដំបូងយើងធ្វើ interpolation បន្តិចម្តងៗលើកំពូលទាំងពីរនៃអង្កត់ទាំងពីរដែលបង្កើតឡើងដោយចំណុចទាំងបី ដោយប្រើតម្លៃចាប់ពី 0 ដល់ 1។ វិធីនេះផ្តល់ឱ្យយើងនូវចំណុចពីរដែលផ្លាស់ទីតាមបណ្តោយអង្កត់ទាំងនោះនៅពេលយើងផ្លាស់ប្តូរតម្លៃ ``t`` ពី 0 ទៅ 1។

.. tabs::
 .. code-tab:: gdscript GDScript

    func _quadratic_bezier(p0: Vector2, p1: Vector2, p2: Vector2, t: float):
        var q0 = p0.lerp(p1, t)
        var q1 = p1.lerp(p2, t)

 .. code-tab:: csharp

    private Vector2 QuadraticBezier(Vector2 p0, Vector2 p1, Vector2 p2, float t)
    {
        Vector2 q0 = p0.Lerp(p1, t);
        Vector2 q1 = p1.Lerp(p2, t);
    }

បន្ទាប់មកយើងធ្វើ interpolation លើ ``q0`` និង ``q1`` ដើម្បីទទួលបានចំណុចតែមួយ ``r`` ដែលផ្លាស់ទីតាមបណ្តោយខ្សែកោង។

.. tabs::
 .. code-tab:: gdscript GDScript

        var r = q0.lerp(q1, t)
        return r

 .. code-tab:: csharp

        Vector2 r = q0.Lerp(q1, t);
        return r;

ខ្សែកោងប្រភេទនេះត្រូវបានគេហៅថាខ្សែកោង *Quadratic Bezier*។

.. image:: img/bezier_quadratic_points2.gif

*(ប្រភពរូបភាព៖ Wikipedia)*

Cubic Bezier
------------

ដោយផ្អែកលើឧទាហរណ៍មុន យើងអាចទទួលបានការគ្រប់គ្រងកាន់តែច្រើនដោយធ្វើ interpolation រវាងចំណុចចំនួនបួន។

.. image:: img/bezier_cubic_points.png

ដំបូងយើងប្រើអនុគមន៍ដែលមានប៉ារ៉ាម៉ែត្របួន ដើម្បីទទួលយកចំណុចបួនជាទិន្នន័យបញ្ចូលគឺ ``p0``, ``p1``, ``p2`` និង ``p3``៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _cubic_bezier(p0: Vector2, p1: Vector2, p2: Vector2, p3: Vector2, t: float):

 .. code-tab:: csharp

    public Vector2 CubicBezier(Vector2 p0, Vector2 p1, Vector2 p2, Vector2 p3, float t)
    {

    }

យើងអនុវត្ត linear interpolation ទៅលើគូចំណុចនីមួយៗ ដើម្បីបង្រួមពួកវាឱ្យនៅសល់បី៖

.. tabs::
 .. code-tab:: gdscript GDScript

        var q0 = p0.lerp(p1, t)
        var q1 = p1.lerp(p2, t)
        var q2 = p2.lerp(p3, t)

 .. code-tab:: csharp

        Vector2 q0 = p0.Lerp(p1, t);
        Vector2 q1 = p1.Lerp(p2, t);
        Vector2 q2 = p2.Lerp(p3, t);

បន្ទាប់មកយើងយកចំណុចទាំងបីនោះមកបង្រួមឱ្យនៅសល់ពីរ៖

.. tabs::
 .. code-tab:: gdscript GDScript

        var r0 = q0.lerp(q1, t)
        var r1 = q1.lerp(q2, t)

 .. code-tab:: csharp

        Vector2 r0 = q0.Lerp(q1, t);
        Vector2 r1 = q1.Lerp(q2, t);

ហើយនៅសល់មួយ៖

.. tabs::
 .. code-tab:: gdscript GDScript

        var s = r0.lerp(r1, t)
        return s

 .. code-tab:: csharp

        Vector2 s = r0.Lerp(r1, t);
        return s;

ខាងក្រោមនេះជាអនុគមន៍ពេញលេញ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _cubic_bezier(p0: Vector2, p1: Vector2, p2: Vector2, p3: Vector2, t: float):
        var q0 = p0.lerp(p1, t)
        var q1 = p1.lerp(p2, t)
        var q2 = p2.lerp(p3, t)

        var r0 = q0.lerp(q1, t)
        var r1 = q1.lerp(q2, t)

        var s = r0.lerp(r1, t)
        return s

 .. code-tab:: csharp

    private Vector2 CubicBezier(Vector2 p0, Vector2 p1, Vector2 p2, Vector2 p3, float t)
    {
        Vector2 q0 = p0.Lerp(p1, t);
        Vector2 q1 = p1.Lerp(p2, t);
        Vector2 q2 = p2.Lerp(p3, t);

        Vector2 r0 = q0.Lerp(q1, t);
        Vector2 r1 = q1.Lerp(q2, t);

        Vector2 s = r0.Lerp(r1, t);
        return s;
    }

លទ្ធផលនឹងក្លាយជាខ្សែកោងរលូនដែលធ្វើ interpolation រវាងចំណុចទាំងបួន៖

.. image:: img/bezier_cubic_points.gif

*(ប្រភពរូបភាព៖ Wikipedia)*

.. note:: Cubic Bezier interpolation ដំណើរការដូចគ្នានៅក្នុង 3D ដោយគ្រាន់តែប្រើ ``Vector3``
          ជំនួសឱ្យ ``Vector2``។

ការបន្ថែមចំណុចបញ្ជា
-------------------

ដោយផ្អែកលើ Cubic Bezier យើងអាចផ្លាស់ប្តូររបៀបដែលចំណុចពីរដំណើរការដើម្បីគ្រប់គ្រងរាងនៃខ្សែកោងរបស់យើងដោយសេរី។ ជំនួសឱ្យការមាន ``p0``, ``p1``, ``p2`` និង ``p3`` យើងនឹងរក្សាទុកពួកវាជា៖

* ``point0 = p0``: គឺជាចំណុចទីមួយ ដែលជាប្រភពដើម
* ``control0 = p1 - p0``: គឺជាវ៉ិចទ័រធៀបនឹងចំណុចទីមួយ
* ``control1 = p2 - p3``: គឺជាវ៉ិចទ័រធៀបនឹងចំណុចទីពីរ
* ``point1 = p3``: គឺជាចំណុចទីពីរ ដែលជាគោលដៅ

តាមវិធីនេះ យើងមានចំណុចពីរ និងចំណុចបញ្ជាពីរដែលជាវ៉ិចទ័រធៀបនឹងចំណុចរៀងៗខ្លួន។ ប្រសិនបើអ្នកធ្លាប់ប្រើកម្មវិធីក្រាហ្វិក ឬគំនូរជីវចលពីមុនមក នេះប្រហែលជាមើលទៅស្គាល់៖

.. image:: img/bezier_cubic_handles.png

នេះជារបៀបដែលកម្មវិធីក្រាហ្វិកបង្ហាញខ្សែកោង Bezier ដល់អ្នកប្រើប្រាស់ និងជារបៀបដែលពួកវាដំណើរការ និងមើលទៅនៅក្នុង Godot។

Curve2D, Curve3D, Path2D និង Path3D
-----------------------------------

នៅក្នុង Godot មានប្រភេទធនធាន (resource) ពីរដើម្បីរក្សាទុកខ្សែកោងដែលមានប្រវែងណាមួយប្រកបដោយប្រសិទ្ធភាពគឺ៖
:ref:`Curve2D <class_Curve2D>` និង :ref:`Curve3D <class_Curve3D>` (សម្រាប់ 2D និង 3D រៀងគ្នា)។

ពួកវាជារឿយៗត្រូវបានផ្សារភ្ជាប់ជាមួយ node រៀងៗខ្លួនរបស់ពួកវាគឺ៖ :ref:`Path2D <class_Path2D>` និង :ref:`Path3D <class_Path3D>`។

.. image:: img/bezier_path_2d.png

ទោះជាយ៉ាងណាក៏ដោយ ការប្រើប្រាស់ពួកវាអាចមិនច្បាស់លាស់ទាំងស្រុងនោះទេ ដូច្នេះខាងក្រោមនេះគឺជាការពិពណ៌នាអំពីករណីប្រើប្រាស់ទូទៅបំផុតសម្រាប់ខ្សែកោង Bezier។

ការវាយតម្លៃ (Evaluating)
------------------------

ការវាយតម្លៃពួកវាតែមួយមុខអាចជាជម្រើសមួយ ប៉ុន្តែក្នុងករណីភាគច្រើនវាមិនសូវមានប្រយោជន៍ទេ។ គុណវិបត្តិធំមួយជាមួយខ្សែកោង Bezier គឺថាប្រសិនបើអ្នកឆ្លងកាត់ពួកវាក្នុងល្បឿនថេរ ពី ``t = 0`` ទៅ ``t = 1`` ការធ្វើ interpolation ពិតប្រាកដនឹង *មិន* ផ្លាស់ទីក្នុងល្បឿនថេរនោះទេ។ ល្បឿនក៏ជាការធ្វើ interpolation រវាងចម្ងាយរវាងចំណុច ``p0``, ``p1``, ``p2`` និង ``p3`` ផងដែរ ហើយមិនមានវិធីគណិតវិទ្យាសាមញ្ញដើម្បីឆ្លងកាត់ខ្សែកោងក្នុងល្បឿនថេរនោះទេ។

ចូរយើងធ្វើឧទាហរណ៍មួយជាមួយកូដគំរូខាងក្រោម៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var t = 0.0

    func _process(delta):
        t += delta
        position = _cubic_bezier(p0, p1, p2, p3, t)

 .. code-tab:: csharp

    private float _t = 0.0f;

    public override void _Process(double delta)
    {
        _t += (float)delta;
        Position = CubicBezier(p0, p1, p2, p3, _t);
    }

.. image:: img/bezier_interpolation_speed.gif

ដូចដែលអ្នកអាចឃើញ ល្បឿន (គិតជាភីកសែលក្នុងមួយវិនាទី) នៃរង្វង់មានការប្រែប្រួល ទោះបីជា ``t`` ត្រូវបានបង្កើនក្នុងល្បឿនថេរក៏ដោយ។ នេះធ្វើឱ្យខ្សែកោង bezier ពិបាកប្រើសម្រាប់កិច្ចការជាក់ស្តែងភ្លាមៗដោយផ្ទាល់។

ការគូរ (Drawing)
----------------

ការគូរខ្សែកោង bezier (ឬវត្ថុដែលផ្អែកលើខ្សែកោង) គឺជាករណីប្រើប្រាស់ទូទៅមួយ ប៉ុន្តែវាក៏មិនងាយស្រួលដែរ។ សម្រាប់ស្ទើរតែគ្រប់ករណីទាំងអស់ ខ្សែកោង Bezier ចាំបាច់ត្រូវបម្លែងទៅជាអង្កត់មួយចំនួន។ ទោះជាយ៉ាងណាក៏ដោយ ជាធម្មតាវាពិបាកដោយមិនបង្កើតចំនួនអង្កត់ច្រើនពេក។

មូលហេតុគឺថាផ្នែកខ្លះនៃខ្សែកោង (ជាពិសេសកន្លែងកោងជ្រុង) អាចត្រូវការចំនួនចំណុចច្រើនគួរសម ខណៈពេលដែលផ្នែកផ្សេងទៀតប្រហែលជាមិនត្រូវការទេ៖

.. image:: img/bezier_point_amount.png

លើសពីនេះ ប្រសិនបើចំណុចបញ្ជាទាំងពីរគឺ ``0, 0`` (សូមចងចាំថាពួកវាជាវ៉ិចទ័រធៀប) នោះខ្សែកោង Bezier នឹងគ្រាន់តែជាបន្ទាត់ត្រង់ប៉ុណ្ណោះ (ដូច្នេះការគូរចំណុចច្រើននឹងខ្ជះខ្ជាយ)។

មុនពេលគូរខ្សែកោង Bezier ចាំបាច់ត្រូវមាន *tessellation*។ ជាញឹកញាប់ វាត្រូវបានធ្វើដោយអនុគមន៍ recursive ឬ divide and conquer ដែលបំបែកខ្សែកោងរហូតដល់កម្រិតកោងក្លាយជាតិចជាងកម្រិតកំណត់ជាក់លាក់មួយ។

ថ្នាក់ *Curve* ផ្តល់មុខងារនេះតាមរយៈអនុគមន៍
:ref:`Curve2D.tessellate() <class_Curve2D_method_tessellate>` (ដែលទទួលយកអាគុយម៉ង់ជម្រើស ``stages`` នៃ recursion និង ``tolerance`` នៃមុំ)។ តាមវិធីនេះ ការគូរអ្វីមួយដោយផ្អែកលើខ្សែកោងគឺកាន់តែងាយស្រួល។

ការឆ្លងកាត់ (Traversal)
-----------------------

ករណីប្រើប្រាស់ទូទៅចុងក្រោយសម្រាប់ខ្សែកោងគឺការឆ្លងកាត់តាមពួកវា។ ដោយសារអ្វីដែលបានលើកឡើងពីមុនទាក់ទងនឹងល្បឿនថេរ ការងារនេះក៏ពិបាកផងដែរ។

ដើម្បីធ្វើឱ្យវាកាន់តែងាយស្រួល ខ្សែកោងចាំបាច់ត្រូវ *baked* (គណនាទុកជាមុន) ទៅជាចំណុចដែលមានចម្ងាយស្មើៗគ្នា។ តាមវិធីនេះ ពួកវាអាចត្រូវបានប៉ាន់ស្មានជាមួយនឹង interpolation ធម្មតា (ដែលអាចកែលម្អបន្ថែមទៀតជាមួយនឹងជម្រើស cubic)។ ដើម្បីធ្វើដូចនេះ គ្រាន់តែប្រើវិធីសាស្ត្រ :ref:`Curve3D.sample_baked()<class_Curve3D_method_sample_baked>` រួមជាមួយ
:ref:`Curve2D.get_baked_length()<class_Curve2D_method_get_baked_length>`។ ការហៅលើកដំបូងទៅកាន់វិធីសាស្ត្រណាមួយក្នុងចំណោមពួកវា នឹងធ្វើការ bake ខ្សែកោងនៅខាងក្នុងដោយស្វ័យប្រវត្តិ។

បន្ទាប់មក ការឆ្លងកាត់ក្នុងល្បឿនថេរអាចត្រូវបានធ្វើឡើងដោយប្រើកូដគំរូខាងក្រោម៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var t = 0.0

    func _process(delta):
        t += delta
        position = curve.sample_baked(t * curve.get_baked_length(), true)

 .. code-tab:: csharp

    private float _t = 0.0f;

    public override void _Process(double delta)
    {
        _t += (float)delta;
        Position = curve.SampleBaked(_t * curve.GetBakedLength(), true);
    }

ហើយលទ្ធផលនឹងផ្លាស់ទីក្នុងល្បឿនថេរ៖

.. image:: img/bezier_interpolation_baked.gif
