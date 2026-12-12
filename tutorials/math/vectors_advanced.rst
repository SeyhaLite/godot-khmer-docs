.. _doc_vectors_advanced:

គណិតវិទ្យាវ៉ិចទ័រកម្រិតខ្ពស់ (Advanced vector math)
====================================================

ប្លង់ (Planes)
~~~~~~~~~~~~~~

Dot product មានលក្ខណៈសម្បត្តិគួរឱ្យចាប់អារម្មណ៍មួយទៀតជាមួយនឹងវ៉ិចទ័រឯកតា។
ស្រមៃថាមានប្លង់មួយកាត់តាមគល់ និងកែងទៅនឹងវ៉ិចទ័រនោះ។ ប្លង់បែងចែកលំហទាំងមូលទៅជាផ្នែកវិជ្ជមាន (ខាងលើប្លង់) និងផ្នែកអវិជ្ជមាន (ខាងក្រោមប្លង់) ហើយ (ផ្ទុយពីជំនឿទូទៅ) អ្នកក៏អាចប្រើគណិតវិទ្យារបស់វានៅក្នុង 2D ផងដែរ៖

.. image:: img/tutovec10.png

វ៉ិចទ័រឯកតាដែលកែងទៅនឹងផ្ទៃមួយ (ដូច្នេះ ពួកវាពិពណ៌នាអំពីទិសដៅនៃផ្ទៃនោះ) ត្រូវបានគេហៅថា **វ៉ិចទ័រណរម៉ាល់ឯកតា (unit normal vectors)**។ ទោះជាយ៉ាងណាក៏ដោយ ជាធម្មតាពួកវាត្រូវបានកាត់ខ្លីហៅថា *normals*។ Normals លេចឡើងនៅក្នុងប្លង់, ធរណីមាត្រ 3D (ដើម្បីកំណត់ថាតើមុខ ឬកំពូលនីមួយៗបែរទៅខាងណា) ។ល។ **normal** *គឺ* ជា **វ៉ិចទ័រឯកតា** ប៉ុន្តែវាត្រូវបានហៅថា *normal* ដោយសារតែការប្រើប្រាស់របស់វា។ (ដូចគ្នានឹងយើងហៅ (0,0) ថាជា Origin ដែរ!)។

ប្លង់កាត់តាមគល់ ហើយផ្ទៃរបស់វាកែងទៅនឹងវ៉ិចទ័រឯកតា (ឬ *normal*)។ ផ្នែកដែលវ៉ិចទ័រចង្អុលទៅគឺជាលំហពាក់កណ្តាលវិជ្ជមាន (positive half-space) ខណៈដែលផ្នែកម្ខាងទៀតគឺជាលំហពាក់កណ្តាលអវិជ្ជមាន (negative half-space)។ នៅក្នុង 3D នេះគឺដូចគ្នាបេះបិទ លើកលែងតែប្លង់គឺជាផ្ទៃគ្មានព្រំដែន (ស្រមៃមើលសន្លឹកក្រដាសរាបស្មើគ្មានព្រំដែនដែលអ្នកអាចបង្វែរទិសដៅបាន និងត្រូវបានខ្ទាស់ជាប់នឹងគល់) ជំនួសឱ្យបន្ទាត់មួយ។

ចម្ងាយទៅកាន់ប្លង់
------------------

ឥឡូវនេះវាច្បាស់ហើយថាអ្វីទៅជាប្លង់ ចូរយើងត្រឡប់ទៅ dot product វិញ។
Dot product រវាង **វ៉ិចទ័រឯកតា** និង **ចំណុចណាមួយក្នុងលំហ** (បាទ លើកនេះយើងធ្វើ dot product រវាងវ៉ិចទ័រ និងទីតាំង) ត្រឡប់មកវិញនូវ **ចម្ងាយពីចំណុចទៅកាន់ប្លង់**៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var distance = normal.dot(point)

 .. code-tab:: csharp

    var distance = normal.Dot(point);

ប៉ុន្តែមិនមែនគ្រាន់តែជាចម្ងាយដាច់ខាតទេ ប្រសិនបើចំណុចស្ថិតនៅក្នុងលំហពាក់កណ្តាលអវិជ្ជមាន ចម្ងាយនោះក៏នឹងអវិជ្ជមានផងដែរ៖

.. image:: img/tutovec11.png

នេះអនុញ្ញាតឱ្យយើងដឹងថាតើចំណុចមួយស្ថិតនៅខាងណានៃប្លង់។

ឆ្ងាយពីគល់ (Away from the origin)
-----------------------------------

ខ្ញុំដឹងថាអ្នកកំពុងគិតអ្វី! រហូតមកដល់ពេលនេះវាល្អហើយ ប៉ុន្តែប្លង់ *ពិតប្រាកដ* មាននៅគ្រប់ទីកន្លែងក្នុងលំហ មិនមែនគ្រាន់តែកាត់តាមគល់នោះទេ។ អ្នកចង់បានការប្រើប្រាស់ *ប្លង់* ពិតប្រាកដ ហើយអ្នកចង់បានវា *ឥឡូវនេះ*។

សូមចងចាំថាប្លង់មិនត្រឹមតែបែងចែកលំហជាពីរប៉ុណ្ណោះទេ ប៉ុន្តែវាក៏មាន *ប៉ូល (polarity)* ផងដែរ។ នេះមានន័យថាវាអាចទៅរួចក្នុងការមានប្លង់ដែលត្រួតស៊ីគ្នាយ៉ាងល្អឥតខ្ចោះ ប៉ុន្តែលំហពាក់កណ្តាលអវិជ្ជមាន និងវិជ្ជមានរបស់ពួកវាត្រូវបានប្តូរគ្នា។

ដោយគិតដល់ចំណុចនេះ ចូរយើងពិពណ៌នាប្លង់ពេញលេញជា **normal** *N* និងស្កាលែរ **ចម្ងាយពីគល់** *D*។ ដូច្នេះ ប្លង់របស់យើងត្រូវបានតំណាងដោយ N និង D។ ឧទាហរណ៍៖

.. image:: img/tutovec12.png

សម្រាប់គណិតវិទ្យា 3D Godot ផ្តល់ប្រភេទស្រាប់ :ref:`Plane <class_Plane>` ដែលដោះស្រាយរឿងនេះ។

ជាមូលដ្ឋាន N និង D អាចតំណាងឱ្យប្លង់ណាមួយក្នុងលំហ មិនថាសម្រាប់ 2D ឬ 3D ទេ (អាស្រ័យលើចំនួនវិមាត្រនៃ N) ហើយគណិតវិទ្យាគឺដូចគ្នាសម្រាប់ទាំងពីរ។ វាដូចគ្នានឹងមុនដែរ ប៉ុន្តែ D គឺជាចម្ងាយពីគល់ទៅកាន់ប្លង់ ដោយធ្វើដំណើរតាមទិសដៅ N។ ជាឧទាហរណ៍ ស្រមៃថាអ្នកចង់ទៅដល់ចំណុចមួយនៅលើប្លង់ អ្នកគ្រាន់តែធ្វើ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var point_in_plane = N*D

 .. code-tab:: csharp

    var pointInPlane = N * D;

នេះនឹងពន្លាត (ផ្លាស់ប្តូរទំហំ) វ៉ិចទ័រ normal ហើយធ្វើឱ្យវាប៉ះប្លង់។ គណិតវិទ្យានេះអាចមើលទៅច្របូកច្របល់ ប៉ុន្តែតាមពិតវាសាមញ្ញជាងអ្វីដែលវាមើលទៅ។ ប្រសិនបើយើងចង់ប្រាប់ម្តងទៀតអំពីចម្ងាយពីចំណុចទៅកាន់ប្លង់ យើងធ្វើដូចគ្នា ប៉ុន្តែលៃតម្រូវសម្រាប់ចម្ងាយ D៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var distance = N.dot(point) - D

 .. code-tab:: csharp

    var distance = N.Dot(point) - D;

រឿងដូចគ្នានេះ ដោយប្រើអនុគមន៍ដែលមានស្រាប់៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var distance = plane.distance_to(point)

 .. code-tab:: csharp

    var distance = plane.DistanceTo(point);

នេះនឹងត្រឡប់ចម្ងាយវិជ្ជមាន ឬអវិជ្ជមានម្តងទៀត។

ការត្រឡប់ប៉ូល (polarity) នៃប្លង់អាចត្រូវបានធ្វើដោយដាក់សញ្ញាដកទាំង N និង D។ នេះនឹងបង្កើតបានជាប្លង់នៅទីតាំងដដែល ប៉ុន្តែជាមួយនឹងលំហពាក់កណ្តាលអវិជ្ជមាន និងវិជ្ជមានដែលបញ្ច្រាសគ្នា៖

.. tabs::
 .. code-tab:: gdscript GDScript

    N = -N
    D = -D

 .. code-tab:: csharp

    N = -N;
    D = -D;

Godot ក៏អនុវត្តសញ្ញានេះនៅក្នុង :ref:`Plane <class_Plane>` ផងដែរ។ ដូច្នេះ ការប្រើទម្រង់ខាងក្រោមនឹងដំណើរការដូចការរំពឹងទុក៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var inverted_plane = -plane

 .. code-tab:: csharp

    var invertedPlane = -plane;

ដូច្នេះ សូមចងចាំថា ការប្រើប្រាស់ជាក់ស្តែងចម្បងរបស់ប្លង់គឺថាយើងអាចគណនាចម្ងាយទៅកាន់វាបាន។ ដូច្នេះ តើនៅពេលណាដែលការគណនាចម្ងាយពីចំណុចមួយទៅប្លង់មានប្រយោជន៍? ចូរយើងមើលឧទាហរណ៍មួយចំនួន។

ការបង្កើតប្លង់ក្នុង 2D
----------------------

ប្លង់ច្បាស់ជាមិនកើតឡើងដោយគ្មានប្រភពទេ ដូច្នេះពួកវាត្រូវតែត្រូវបានបង្កើតឡើង។ ការបង្កើតពួកវាក្នុង 2D គឺងាយស្រួល នេះអាចត្រូវបានធ្វើពី normal (វ៉ិចទ័រឯកតា) និងចំណុចមួយ ឬពីចំណុចពីរក្នុងលំហ។

ក្នុងករណីមាន normal និងចំណុចមួយ ការងារភាគច្រើនត្រូវបានធ្វើរួចហើយ ព្រោះ normal ត្រូវបានគណនារួចហើយ ដូច្នេះគណនា D ពី dot product នៃ normal និងចំណុចនោះ។

.. tabs::
 .. code-tab:: gdscript GDScript

    var N = normal
    var D = normal.dot(point)

 .. code-tab:: csharp

    var N = normal;
    var D = normal.Dot(point);

សម្រាប់ចំណុចពីរក្នុងលំហ តាមពិតមានប្លង់ពីរដែលកាត់តាមពួកវា ដោយចែករំលែកលំហដូចគ្នា ប៉ុន្តែមាន normal ចង្អុលទៅទិសដៅផ្ទុយគ្នា។ ដើម្បីគណនា normal ពីចំណុចទាំងពីរ ត្រូវទទួលបានវ៉ិចទ័រទិសដៅជាមុនសិន ហើយបន្ទាប់មកវាត្រូវបង្វិល 90 ដឺក្រេទៅម្ខាងណាមួយ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # Calculate vector from `a` to `b`.
    var dvec = point_a.direction_to(point_b)
    # Rotate 90 degrees.
    var normal = Vector2(dvec.y, -dvec.x)
    # Alternatively (depending the desired side of the normal):
    # var normal = Vector2(-dvec.y, dvec.x)

 .. code-tab:: csharp

    // Calculate vector from `a` to `b`.
    var dvec = pointA.DirectionTo(pointB);
    // Rotate 90 degrees.
    var normal = new Vector2(dvec.Y, -dvec.X);
    // Alternatively (depending the desired side of the normal):
    // var normal = new Vector2(-dvec.Y, dvec.X);

ផ្នែកដែលនៅសល់គឺដូចគ្នានឹងឧទាហរណ៍មុនដែរ។ ទាំង point_a ឬ point_b នឹងដំណើរការដូចគ្នា ព្រោះពួកវាស្ថិតនៅលើប្លង់ដូចគ្នា៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var N = normal
    var D = normal.dot(point_a)
    # this works the same
    # var D = normal.dot(point_b)

 .. code-tab:: csharp

    var N = normal;
    var D = normal.Dot(pointA);
    // this works the same
    // var D = normal.Dot(pointB);

ការធ្វើដូចគ្នានៅក្នុង 3D គឺស្មុគស្មាញជាងបន្តិច ហើយត្រូវបានពន្យល់នៅខាងក្រោម។

ឧទាហរណ៍មួយចំនួននៃប្លង់
------------------------

ខាងក្រោមនេះគឺជាឧទាហរណ៍នៃអ្វីដែលប្លង់មានប្រយោជន៍សម្រាប់។ ស្រមៃថាអ្នកមានពហុកោណ `ប៉ោង (convex) <https://www.mathsisfun.com/definitions/convex.html>`__ មួយ។ ឧទាហរណ៍ ចតុកោណកែង ចតុកោណព្នាយ ត្រីកោណ ឬគ្រាន់តែជាពហុកោណណាមួយដែលគ្មានជ្រុងកោងចូលខាងក្នុង។

សម្រាប់គ្រប់អង្កត់នៃពហុកោណ យើងគណនាប្លង់ដែលកាត់តាមអង្កត់នោះ។ នៅពេលយើងមានបញ្ជីប្លង់ហើយ យើងអាចធ្វើរឿងល្អៗជាច្រើន ឧទាហរណ៍ ពិនិត្យមើលថាតើចំណុចមួយស្ថិតនៅខាងក្នុងពហុកោណឬអត់។

យើងពិនិត្យឆ្លងកាត់ប្លង់ទាំងអស់ ប្រសិនបើយើងអាចរកឃើញប្លង់មួយដែលចម្ងាយទៅកាន់ចំណុចនោះគឺវិជ្ជមាន នោះចំណុចគឺនៅខាងក្រៅពហុកោណ។ ប្រសិនបើយើងរកមិនឃើញទេ នោះចំណុចគឺនៅខាងក្នុង។

.. image:: img/tutovec13.png

កូដគួរតែមានលក្ខណៈដូចនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var inside = true
    for p in planes:
        # check if distance to plane is positive
        if (p.distance_to(point) > 0):
            inside = false
            break # with one that fails, it's enough

 .. code-tab:: csharp

    var inside = true;
    foreach (var p in planes)
    {
        // check if distance to plane is positive
        if (p.DistanceTo(point) > 0)
        {
            inside = false;
            break; // with one that fails, it's enough
        }
    }

ឡូយណាស់មែនទេ? ប៉ុន្តែនេះកាន់តែប្រសើរជាងនេះទៅទៀត! ដោយប្រើការខិតខំប្រឹងប្រែងបន្ថែមបន្តិច តក្កវិទ្យាស្រដៀងគ្នានេះនឹងអនុញ្ញាតឱ្យយើងដឹងថាតើពហុកោណប៉ោងពីរកំពុងត្រួតស៊ីគ្នាឬអត់ផងដែរ។ នេះត្រូវបានគេហៅថា Separating Axis Theorem (ឬ SAT) ហើយម៉ាស៊ីនរូបវិទ្យា (physics engines) ភាគច្រើនប្រើវិធីនេះដើម្បីរកមើលការប៉ះទង្គិច។

ជាមួយនឹងចំណុចមួយ គ្រាន់តែពិនិត្យមើលថាតើប្លង់មួយត្រឡប់ចម្ងាយវិជ្ជមានឬអត់ គឺគ្រប់គ្រាន់ដើម្បីប្រាប់ថាតើចំណុចនោះនៅខាងក្រៅឬអត់។ ជាមួយនឹងពហុកោណមួយទៀត យើងត្រូវរកប្លង់មួយដែល *ចំណុចទាំងអស់នៃពហុកោណផ្សេងទៀត* ត្រឡប់ចម្ងាយវិជ្ជមានទៅកាន់វា។ ការត្រួតពិនិត្យនេះត្រូវបានធ្វើឡើងជាមួយប្លង់នៃ A ធៀបនឹងចំណុចនៃ B ហើយបន្ទាប់មកជាមួយប្លង់នៃ B ធៀបនឹងចំណុចនៃ A៖

.. image:: img/tutovec14.png

កូដគួរតែមានលក្ខណៈដូចនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var overlapping = true

    for p in planes_of_A:
        var all_out = true
        for v in points_of_B:
            if (p.distance_to(v) < 0):
                all_out = false
                break

        if (all_out):
            # a separating plane was found
            # do not continue testing
            overlapping = false
            break

    if (overlapping):
        # only do this check if no separating plane
        # was found in planes of A
        for p in planes_of_B:
            var all_out = true
            for v in points_of_A:
                if (p.distance_to(v) < 0):
                    all_out = false
                    break

            if (all_out):
                overlapping = false
                break

    if (overlapping):
        print("Polygons Collided!")

 .. code-tab:: csharp

        var overlapping = true;

        foreach (Plane plane in planesOfA)
        {
            var allOut = true;
            foreach (Vector3 point in pointsOfB)
            {
                if (plane.DistanceTo(point) < 0)
                {
                    allOut = false;
                    break;
                }
            }

            if (allOut)
            {
                // a separating plane was found
                // do not continue testing
                overlapping = false;
                break;
            }
        }

        if (overlapping)
        {
            // only do this check if no separating plane
            // was found in planes of A
            foreach (Plane plane in planesOfB)
            {
                var allOut = true;
                foreach (Vector3 point in pointsOfA)
                {
                    if (plane.DistanceTo(point) < 0)
                    {
                        allOut = false;
                        break;
                    }
                }

                if (allOut)
                {
                    overlapping = false;
                    break;
                }
            }
        }

        if (overlapping)
        {
            GD.Print("Polygons Collided!");
        }

ដូចដែលអ្នកអាចឃើញ ប្លង់មានប្រយោជន៍ណាស់ ហើយនេះគ្រាន់តែជាផ្នែកតូចមួយប៉ុណ្ណោះ។ អ្នកប្រហែលជាឆ្ងល់ថាតើមានអ្វីកើតឡើងចំពោះពហុកោណមិនប៉ោង (non-convex)។ ជាធម្មតា រឿងនេះត្រូវបានដោះស្រាយដោយបំបែកពហុកោណផត (concave polygon) ទៅជាពហុកោណប៉ោងតូចៗ ឬប្រើបច្ចេកទេសដូចជា BSP (ដែលមិនសូវប្រើច្រើននាពេលបច្ចុប្បន្ន)។

ការរកមើលការប៉ះទង្គិចក្នុង 3D
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

នេះគឺជាផ្នែកបន្ថែមពិសេសមួយទៀត ដែលជារង្វាន់សម្រាប់ការអត់ធ្មត់ និងការតាមដានមេរៀនដ៏វែងនេះ។ នេះជាចំណេះដឹងមានប្រយោជន៍មួយទៀត។ វាប្រហែលជាមិនមែនជាអ្វីដែលមានករណីប្រើប្រាស់ដោយផ្ទាល់ទេ (Godot ធ្វើការរកមើលការប៉ះទង្គិចបានយ៉ាងល្អរួចទៅហើយ) ប៉ុន្តែវាត្រូវបានប្រើដោយម៉ាស៊ីនរូបវិទ្យា និងបណ្ណាល័យរកមើលការប៉ះទង្គិចស្ទើរតែទាំងអស់ :)

ចាំបានទេថាការបម្លែងរាងប៉ោងក្នុង 2D ទៅជា array នៃប្លង់ 2D មានប្រយោជន៍សម្រាប់ការរកមើលការប៉ះទង្គិច? អ្នកអាចរកឃើញថាតើចំណុចមួយស្ថិតនៅខាងក្នុងរាងប៉ោងណាមួយ ឬថាតើរាងប៉ោង 2D ពីរកំពុងត្រួតស៊ីគ្នាឬអត់។

មែនហើយ វិធីនេះដំណើរការក្នុង 3D ផងដែរ ប្រសិនបើរាងពហុមុខ 3D ពីរកំពុងប៉ះទង្គិចគ្នា អ្នកនឹងមិនអាចរកឃើញប្លង់បំបែក (separating plane) បានទេ។ ប្រសិនបើរកឃើញប្លង់បំបែក នោះរាងទាំងពីរពិតជាមិនប៉ះទង្គិចគ្នាទេ។

ដើម្បីរំលឹកឡើងវិញបន្តិច ប្លង់បំបែកមានន័យថាកំពូលទាំងអស់នៃពហុកោណ A ស្ថិតនៅម្ខាងនៃប្លង់ ហើយកំពូលទាំងអស់នៃពហុកោណ B ស្ថិតនៅម្ខាងទៀត។ ប្លង់នេះតែងតែជាប្លង់មុខ (face-plane) មួយនៃពហុកោណ A ឬពហុកោណ B។

ទោះជាយ៉ាងណាក៏ដោយ នៅក្នុង 3D មានបញ្ហាមួយចំពោះវិធីសាស្ត្រនេះ ព្រោះវាអាចទៅរួចដែលថាក្នុងករណីខ្លះ មិនអាចរកឃើញប្លង់បំបែកបានទេ។ នេះគឺជាឧទាហរណ៍នៃស្ថានភាពបែបនេះ៖

.. image:: img/tutovec22.png

ដើម្បីជៀសវាងបញ្ហានេះ ប្លង់បន្ថែមមួយចំនួនត្រូវធ្វើតេស្តជាឧបករណ៍បំបែក ប្លង់ទាំងនេះគឺជា cross product រវាងគែមនៃពហុកោណ A និងគែមនៃពហុកោណ B៖

.. image:: img/tutovec23.png

ដូច្នេះ អាល់ហ្គោរីតចុងក្រោយមានលក្ខណៈដូចនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var overlapping = true

    for p in planes_of_A:
        var all_out = true
        for v in points_of_B:
            if (p.distance_to(v) < 0):
                all_out = false
                break

        if (all_out):
            # a separating plane was found
            # do not continue testing
            overlapping = false
            break

    if (overlapping):
        # only do this check if no separating plane
        # was found in planes of A
        for p in planes_of_B:
            var all_out = true
            for v in points_of_A:
                if (p.distance_to(v) < 0):
                    all_out = false
                    break

            if (all_out):
                overlapping = false
                break

    if (overlapping):
        for ea in edges_of_A:
            for eb in edges_of_B:
                var n = ea.cross(eb)
                if (n.length() == 0):
                    continue

                var max_A = -1e20 # tiny number
                var min_A = 1e20 # huge number

                # we are using the dot product directly
                # so we can map a maximum and minimum range
                # for each polygon, then check if they
                # overlap.

                for v in points_of_A:
                    var d = n.dot(v)
                    max_A = max(max_A, d)
                    min_A = min(min_A, d)

                var max_B = -1e20 # tiny number
                var min_B = 1e20 # huge number

                for v in points_of_B:
                    var d = n.dot(v)
                    max_B = max(max_B, d)
                    min_B = min(min_B, d)

                if (min_A > max_B or min_B > max_A):
                    # not overlapping!
                    overlapping = false
                    break

            if (not overlapping):
                break

    if (overlapping):
       print("Polygons collided!")

 .. code-tab:: csharp

    var overlapping = true;

    foreach (Plane plane in planesOfA)
    {
        var allOut = true;
        foreach (Vector3 point in pointsOfB)
        {
            if (plane.DistanceTo(point) < 0)
            {
                allOut = false;
                break;
            }
        }

        if (allOut)
        {
            // a separating plane was found
            // do not continue testing
            overlapping = false;
            break;
        }
    }

    if (overlapping)
    {
        // only do this check if no separating plane
        // was found in planes of A
        foreach (Plane plane in planesOfB)
        {
            var allOut = true;
            foreach (Vector3 point in pointsOfA)
            {
                if (plane.DistanceTo(point) < 0)
                {
                    allOut = false;
                    break;
                }
            }

            if (allOut)
            {
                overlapping = false;
                break;
            }
        }
    }

    if (overlapping)
    {
        foreach (Vector3 edgeA in edgesOfA)
        {
            foreach (Vector3 edgeB in edgesOfB)
            {
                var normal = edgeA.Cross(edgeB);
                if (normal.Length() == 0)
                {
                    continue;
                }

                var maxA = float.MinValue; // tiny number
                var minA = float.MaxValue; // huge number

                // we are using the dot product directly
                // so we can map a maximum and minimum range
                // for each polygon, then check if they
                // overlap.

                foreach (Vector3 point in pointsOfA)
                {
                    var distance = normal.Dot(point);
                    maxA = Mathf.Max(maxA, distance);
                    minA = Mathf.Min(minA, distance);
                }

                var maxB = float.MinValue; // tiny number
                var minB = float.MaxValue; // huge number

                foreach (Vector3 point in pointsOfB)
                {
                    var distance = normal.Dot(point);
                    maxB = Mathf.Max(maxB, distance);
                    minB = Mathf.Min(minB, distance);
                }

                if (minA > maxB || minB > maxA)
                {
                    // not overlapping!
                    overlapping = false;
                    break;
                }
            }

            if (!overlapping)
            {
                break;
            }

        }
    }

    if (overlapping)
    {
        GD.Print("Polygons Collided!");
    }

ព័ត៌មានបន្ថែម
~~~~~~~~~~~~~

សម្រាប់ព័ត៌មានបន្ថែមអំពីការប្រើប្រាស់គណិតវិទ្យាវ៉ិចទ័រនៅក្នុង Godot សូមមើលអត្ថបទខាងក្រោម៖

- :ref:`doc_matrices_and_transforms`

ប្រសិនបើអ្នកចង់បានការពន្យល់បន្ថែម អ្នកគួរតែទស្សនាកម្រងវីដេអូដ៏ល្អរបស់ 3Blue1Brown
`Essence of Linear Algebra <https://www.youtube.com/watch?v=fNk_zzaMoSs&list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab>`_.
