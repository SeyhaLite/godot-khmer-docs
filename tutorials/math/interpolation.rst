.. _doc_interpolation:

ការធ្វើ Interpolation
=======================

Interpolation គឺជាប្រតិបត្តិការទូទៅមួយក្នុងការសរសេរកម្មវិធីក្រាហ្វិក ដែលប្រើសម្រាប់លាយបញ្ចូលគ្នា ឬផ្លាស់ប្តូររវាងតម្លៃពីរ។ Interpolation ក៏អាចប្រើដើម្បីធ្វើឱ្យចលនា ការបង្វិល និងអ្វីៗផ្សេងទៀតមានភាពរលូនផងដែរ។ វាជាការល្អក្នុងការស្វែងយល់ឱ្យបានច្បាស់អំពីវា ដើម្បីពង្រីកចំណេះដឹងរបស់អ្នកក្នុងនាមជាអ្នកអភិវឌ្ឍន៍ហ្គេម។

គំនិតជាមូលដ្ឋានគឺថាអ្នកចង់ផ្លាស់ប្តូរពី A ទៅ B។ តម្លៃ ``t`` តំណាងឱ្យស្ថានភាពនៅចន្លោះកណ្តាល។

ឧទាហរណ៍ ប្រសិនបើ ``t`` ស្មើ 0 នោះស្ថានភាពគឺនៅ A។ ប្រសិនបើ ``t`` ស្មើ 1 នោះស្ថានភាពគឺនៅ B។ អ្វីៗដែលនៅចន្លោះនោះគឺជា *interpolation*។

រវាងចំនួនពិត (floating-point) ពីរ interpolation អាចត្រូវបានសរសេរជារូបមន្ត៖

::

    interpolation = A * (1 - t) + B * t

ហើយជារឿយៗត្រូវបានសម្រួលទៅជា៖

::

    interpolation = A + (B - A) * t

ឈ្មោះនៃប្រភេទ interpolation នេះ ដែលបម្លែងតម្លៃមួយទៅតម្លៃមួយទៀតក្នុង *ល្បឿនថេរ* ត្រូវបានគេហៅថា *"linear"* (លីនេអ៊ែរ)។ ដូច្នេះ នៅពេលអ្នកឮអំពី *Linear Interpolation* អ្នកដឹងថាពួកគេកំពុងសំដៅលើរូបមន្តនេះ។

មានប្រភេទ interpolation ផ្សេងទៀត ដែលនឹងមិនត្រូវបានលើកយកមកបង្ហាញនៅទីនេះទេ។ អត្ថបទដែលណែនាំឱ្យអានបន្ទាប់គឺទំព័រ :ref:`Bezier <doc_beziers_and_curves>`។

ការធ្វើ Interpolation លើវ៉ិចទ័រ
-------------------------------

ប្រភេទវ៉ិចទ័រ (:ref:`Vector2 <class_Vector2>` និង :ref:`Vector3 <class_Vector3>`) ក៏អាចធ្វើ interpolation បានដែរ ដោយពួកវាមានអនុគមន៍ងាយស្រួលប្រើសម្រាប់ធ្វើការនេះគឺ
:ref:`Vector2.lerp() <class_Vector2_method_lerp>` និង :ref:`Vector3.lerp() <class_Vector3_method_lerp>`។

សម្រាប់ cubic interpolation ក៏មាន :ref:`Vector2.cubic_interpolate() <class_Vector2_method_cubic_interpolate>` និង :ref:`Vector3.cubic_interpolate() <class_Vector3_method_cubic_interpolate>` ផងដែរ ដែលធ្វើការ interpolation តាមបែប :ref:`Bezier <doc_beziers_and_curves>`។

ខាងក្រោមនេះគឺជាកូដឧទាហរណ៍សម្រាប់ការផ្លាស់ទីពីចំណុច A ទៅ B ដោយប្រើ interpolation៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var t = 0.0

    func _physics_process(delta):
        t += delta * 0.4

        $Sprite2D.position = $A.position.lerp($B.position, t)

 .. code-tab:: csharp

    private float _t = 0.0f;

    public override void _PhysicsProcess(double delta)
    {
        _t += (float)delta * 0.4f;

        Marker2D a = GetNode<Marker2D>("A");
        Marker2D b = GetNode<Marker2D>("B");
        Sprite2D sprite = GetNode<Sprite2D>("Sprite2D");

        sprite.Position = a.Position.Lerp(b.Position, _t);
    }

វានឹងបង្កើតចលនាដូចខាងក្រោម៖

.. image:: img/interpolation_vector.gif

ការធ្វើ Interpolation លើ Transform
----------------------------------

យើងក៏អាចធ្វើ interpolation លើ transform ទាំងមូលបានផងដែរ (ត្រូវប្រាកដថាពួកវាមានមាត្រដ្ឋានស្មើគ្នា ឬយ៉ាងហោចណាស់មានមាត្រដ្ឋានមិនស្មើគ្នាដូចគ្នា)។
សម្រាប់ការនេះ អនុគមន៍ :ref:`Transform3D.interpolate_with() <class_Transform3D_method_interpolate_with>` អាចត្រូវបានប្រើប្រាស់។

ខាងក្រោមនេះគឺជាឧទាហរណ៍នៃការបម្លែងរូបស្វាពី Position1 ទៅ Position2៖

.. image:: img/interpolation_positions.png

ដោយប្រើកូដឧទាហរណ៍ដូចខាងក្រោម៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var t = 0.0

    func _physics_process(delta):
        t += delta

        $Monkey.transform = $Position1.transform.interpolate_with($Position2.transform, t)

 .. code-tab:: csharp

    private float _t = 0.0f;

    public override void _PhysicsProcess(double delta)
    {
        _t += (float)delta;

        Marker3D p1 = GetNode<Marker3D>("Position1");
        Marker3D p2 = GetNode<Marker3D>("Position2");
        CSGMesh3D monkey = GetNode<CSGMesh3D>("Monkey");

        monkey.Transform = p1.Transform.InterpolateWith(p2.Transform, _t);
    }

ហើយម្តងទៀត វានឹងបង្កើតចលនាដូចខាងក្រោម៖

.. image:: img/interpolation_monkey.gif


ការធ្វើឱ្យចលនារលូន
-------------------

Interpolation អាចត្រូវបានប្រើដើម្បីតាមដានតម្លៃគោលដៅដែលកំពុងផ្លាស់ទីយ៉ាងរលូន ដូចជាទីតាំង ឬការបង្វិលជាដើម។ នៅរៀងរាល់ហ្វ្រេម ``lerp()`` ផ្លាស់ទីតម្លៃបច្ចុប្បន្នឆ្ពោះទៅរកតម្លៃគោលដៅតាមភាគរយថេរនៃគម្លាតដែលនៅសល់រវាងតម្លៃទាំងពីរ។
តម្លៃបច្ចុប្បន្ននឹងផ្លាស់ទីយ៉ាងរលូនឆ្ពោះទៅរកគោលដៅ ដោយបន្ថយល្បឿនបន្តិចម្តងៗនៅពេលវាចូលទៅជិត។ ខាងក្រោមនេះគឺជាឧទាហរណ៍នៃរង្វង់មួយដែលដើរតាមម៉ៅដោយប្រើ interpolation smoothing៖

.. tabs::
 .. code-tab:: gdscript GDScript

    const FOLLOW_SPEED = 4.0

    func _physics_process(delta):
        var mouse_pos = get_local_mouse_position()

        $Sprite2D.position = $Sprite2D.position.lerp(mouse_pos, delta * FOLLOW_SPEED)

 .. code-tab:: csharp

    private const float FollowSpeed = 4.0f;

    public override void _PhysicsProcess(double delta)
    {
        Vector2 mousePos = GetLocalMousePosition();

        Sprite2D sprite = GetNode<Sprite2D>("Sprite2D");

        sprite.Position = sprite.Position.Lerp(mousePos, (float)delta * FollowSpeed);
    }

នេះជារបៀបដែលវាបង្ហាញ៖

.. image:: img/interpolation_follow.gif

វិធីនេះមានប្រយោជន៍សម្រាប់ការធ្វើឱ្យចលនាកាមេរ៉ារលូន សម្រាប់សម្ព័ន្ធមិត្តដែលដើរតាមអ្នកលេង (ដោយធានាថាពួកគេស្ថិតក្នុងចម្ងាយជាក់លាក់មួយ) និងសម្រាប់គំរូហ្គេមទូទៅជាច្រើនទៀត។

.. note::
    ទោះបីជាប្រើ ``delta`` ក៏ដោយ រូបមន្តដែលប្រើខាងលើគឺអាស្រ័យលើ framerate ពីព្រោះប៉ារ៉ាម៉ែត្រ ``weight`` នៃ ``lerp()`` តំណាងឱ្យ *ភាគរយ* នៃគម្លាតតម្លៃដែលនៅសល់ មិនមែនជា *បរិមាណដាច់ខាតដែលត្រូវផ្លាស់ប្តូរ* នោះទេ។ នៅក្នុង ``_physics_process()`` ជាធម្មតាវាមិនអីទេ ពីព្រោះរូបវិទ្យាត្រូវបានរំពឹងថានឹងរក្សា framerate ថេរ ហើយដូច្នេះ ``delta`` ត្រូវបានរំពឹងថានឹងនៅថេរ។

    សម្រាប់កំណែ interpolation smoothing ដែលមិនអាស្រ័យលើ framerate និងអាចប្រើក្នុង ``process()`` បានផងដែរ សូមប្រើរូបមន្តខាងក្រោមជំនួសវិញ៖

    .. tabs::
        .. code-tab:: gdscript GDScript

            const FOLLOW_SPEED = 4.0

            func _process(delta):
                var mouse_pos = get_local_mouse_position()
                var weight = 1 - exp(-FOLLOW_SPEED * delta)
                $Sprite2D.position = $Sprite2D.position.lerp(mouse_pos, weight)

        .. code-tab:: csharp

            private const float FollowSpeed = 4.0f;

            public override void _Process(double delta)
            {
                Vector2 mousePos = GetLocalMousePosition();

                Sprite2D sprite = GetNode<Sprite2D>("Sprite2D");
                float weight = 1f - Mathf.Exp(-FollowSpeed * (float)delta);
                sprite.Position = sprite.Position.Lerp(mousePos, weight);
            }

    ការទាញយករូបមន្តនេះគឺហួសពីវិសាលភាពនៃទំព័រនេះ។ សម្រាប់ការពន្យល់ សូមមើល `Improved Lerp Smoothing <https://www.gamedeveloper.com/programming/improved-lerp-smoothing->`__
    ឬទស្សនាវីដេអូ `Lerp smoothing is broken <https://www.youtube.com/watch?v=LSNQuFEDOyQ>`__។
