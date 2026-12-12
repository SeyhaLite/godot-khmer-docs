.. _doc_navigation_using_navigationagents:

ការប្រើប្រាស់ NavigationAgents
==============================

NavigationsAgents គឺជា nodes ជំនួយដែលរួមបញ្ចូលមុខងារ
សម្រាប់ការរកផ្លូវ (pathfinding) ការដើរតាមផ្លូវ (path following) និងការគេចវេះរបស់ភ្នាក់ងារ (agent avoidance) សម្រាប់មេ node ដែលស្នងពី Node2D/3D។
ពួកវាជួយសម្រួលដល់ការហៅទូទៅទៅកាន់ NavigationServer API ក្នុង
នាមឱ្យមេ node តួអង្គតាមរបៀបដែលងាយស្រួលជាងសម្រាប់អ្នកចាប់ផ្តើមដំបូង។

កំណែ 2D និង 3D នៃ NavigationAgents អាចរកបានជា
:ref:`NavigationAgent2D<class_NavigationAgent2D>` និង
:ref:`NavigationAgent3D<class_NavigationAgent3D>` រៀងៗខ្លួន។

Node NavigationAgent ថ្មីនឹងចូលរួមដោយស្វ័យប្រវត្តិទៅក្នុងផែនទីរុករកលំនាំដើមនៅលើ :ref:`World2D<class_World2D>`/:ref:`World3D<class_World3D>`។

Nodes NavigationsAgent គឺស្រេចចិត្ត ហើយមិនមែនជាតម្រូវការតឹងរ៉ឹងដើម្បីប្រើប្រាស់ប្រព័ន្ធរុករកទេ។
មុខងារទាំងមូលរបស់ពួកវាអាចត្រូវបានជំនួសដោយស្គ្រីប និងការហៅដោយផ្ទាល់ទៅកាន់ NavigationServer API។

.. tip::

    សម្រាប់ការប្រើប្រាស់កម្រិតខ្ពស់បន្ថែមទៀត សូមពិចារណា :ref:`doc_navigation_using_navigationpathqueryobjects` ជំនួសឱ្យ nodes NavigationAgent។

ការរកផ្លូវ NavigationAgent
--------------------------

NavigationAgents សួររកផ្លូវរុករកថ្មីនៅលើផែនទីរុករកបច្ចុប្បន្នរបស់ពួកវា នៅពេលដែល ``target_position`` របស់ពួកវាត្រូវបានកំណត់ជាមួយនឹងទីតាំងសកល (global position)។

លទ្ធផលនៃការរកផ្លូវអាចត្រូវបានជះឥទ្ធិពលដោយលក្ខណៈសម្បត្តិដូចខាងក្រោម។

- Bitmask ``navigation_layers`` អាចត្រូវបានប្រើដើម្បីកម្រិត navigation meshes ដែលភ្នាក់ងារអាចប្រើ។
- ``pathfinding_algorithm`` គ្រប់គ្រងរបៀបដែលការរកផ្លូវធ្វើដំណើរឆ្លងកាត់ពហុកោណ navigation mesh ក្នុងការស្វែងរកផ្លូវ។
- ``path_postprocessing`` កំណត់ថាតើ ឬរបៀបដែលច្រកផ្លូវឆៅដែលរកឃើញដោយការរកផ្លូវត្រូវបានផ្លាស់ប្តូរមុនពេលវាត្រូវបានត្រឡប់មកវិញ។
- ``path_metadata_flags`` បើកដំណើរការការប្រមូលទិន្នន័យមេតាចំណុចផ្លូវបន្ថែមដែលត្រឡប់ដោយផ្លូវ។
- លក្ខណៈសម្បត្តិ ``simplify_path`` និង ``simplify_epsilon`` អាចត្រូវបានប្រើដើម្បីដកចេញនូវចំណុចដែលមិនសូវសំខាន់ពីផ្លូវ។

.. warning::

    ការបិទ path meta flags នឹងបិទការបញ្ចេញសញ្ញា (signal emissions) ដែលពាក់ព័ន្ធនៅលើភ្នាក់ងារ។

ការដើរតាមផ្លូវ NavigationAgent
------------------------------

បន្ទាប់ពី ``target_position`` ត្រូវបានកំណត់សម្រាប់ភ្នាក់ងារ ទីតាំងបន្ទាប់ដែលត្រូវដើរតាមក្នុងផ្លូវ
អាចត្រូវបានទាញយកដោយប្រើអនុគមន៍ ``get_next_path_position()``។

នៅពេលដែលទីតាំងផ្លូវបន្ទាប់ត្រូវបានទទួល សូមផ្លាស់ទីមេ node តួអង្គរបស់ភ្នាក់ងារ
ឆ្ពោះទៅកាន់ទីតាំងផ្លូវនេះជាមួយកូដចលនាផ្ទាល់ខ្លួនរបស់អ្នក។

.. note::

    ប្រព័ន្ធរុករកមិនដែលផ្លាស់ទីមេ node នៃ NavigationAgent ឡើយ។
    ចលនាគឺស្ថិតនៅក្នុងដៃរបស់អ្នកប្រើប្រាស់ និងស្គ្រីបផ្ទាល់ខ្លួនរបស់ពួកគេទាំងស្រុង។

NavigationAgents មានតក្កវិជ្ជាខាងក្នុងផ្ទាល់ខ្លួនដើម្បីបន្តជាមួយផ្លូវបច្ចុប្បន្ន និងហៅរកការធ្វើបច្ចុប្បន្នភាព។

អនុគមន៍ ``get_next_path_position()`` ទទួលខុសត្រូវចំពោះការធ្វើបច្ចុប្បន្នភាពស្ថានភាព និងលក្ខណៈសម្បត្តិខាងក្នុងជាច្រើនរបស់ភ្នាក់ងារ។
អនុគមន៍គួរតែត្រូវបានហៅម្តងហើយម្តងទៀត *ម្តង* រៀងរាល់ ``physics_process`` រហូតដល់ ``is_navigation_finished()`` ប្រាប់ថាផ្លូវត្រូវបានបញ្ចប់។
អនុគមន៍មិនគួរត្រូវបានហៅបន្ទាប់ពីទីតាំងគោលដៅ ឬចុងផ្លូវត្រូវបានទៅដល់នោះទេ
ព្រោះវាអាចធ្វើឱ្យភ្នាក់ងារញ័រនៅនឹងកន្លែងដោយសារការធ្វើបច្ចុប្បន្នភាពផ្លូវម្តងហើយម្តងទៀត។
តែងតែពិនិត្យមើលឱ្យបានលឿននៅក្នុងស្គ្រីបជាមួយ ``is_navigation_finished()`` ថាតើផ្លូវត្រូវបានបញ្ចប់ហើយឬនៅ។

លក្ខណៈសម្បត្តិចម្ងាយដូចខាងក្រោមជះឥទ្ធិពលដល់ឥរិយាបថដើរតាមផ្លូវ។

- នៅចម្ងាយ ``path_desired_distance`` ពីទីតាំងផ្លូវបន្ទាប់ ភ្នាក់ងារបង្កើនលិបិក្រមផ្លូវខាងក្នុងរបស់វាទៅកាន់ទីតាំងផ្លូវបន្ទាប់។
- នៅចម្ងាយ ``target_desired_distance`` ពីទីតាំងផ្លូវគោលដៅ ភ្នាក់ងារចាត់ទុកថាទីតាំងគោលដៅត្រូវបានទៅដល់ហើយ និងផ្លូវនៅទីបញ្ចប់របស់វា។
- នៅចម្ងាយ ``path_max_distance`` ពីផ្លូវដ៏ល្អបំផុតទៅកាន់ទីតាំងផ្លូវបន្ទាប់ ភ្នាក់ងារស្នើសុំផ្លូវថ្មី ព្រោះវាត្រូវបានរុញចេញឆ្ងាយពេក។

ការធ្វើបច្ចុប្បន្នភាពសំខាន់ៗទាំងអស់ត្រូវបានកេះជាមួយអនុគមន៍ ``get_next_path_position()``
នៅពេលហៅនៅក្នុង ``_physics_process()``។

NavigationAgents អាចត្រូវបានប្រើជាមួយ ``process`` ប៉ុន្តែនៅតែត្រូវបានកម្រិតត្រឹមការធ្វើបច្ចុប្បន្នភាពតែមួយដែលកើតឡើងនៅក្នុង ``physics_process``។

ឧទាហរណ៍ស្គ្រីបសម្រាប់ nodes ផ្សេងៗដែលប្រើជាទូទៅជាមួយ NavigationAgents អាចរកបានខាងក្រោម។

បញ្ហាទូទៅនៃការដើរតាមផ្លូវ
~~~~~~~~~~~~~~~~~~~~~~~~~~~

មានបញ្ហាអ្នកប្រើប្រាស់ទូទៅមួយចំនួន និងការប្រុងប្រយ័ត្នសំខាន់ៗដែលត្រូវពិចារណានៅពេលសរសេរស្គ្រីបចលនាភ្នាក់ងារ។

- ផ្លូវត្រូវបានត្រឡប់មកវិញទទេ
    ប្រសិនបើភ្នាក់ងារសួររកផ្លូវមុនពេលការធ្វើសមកាលកម្មផែនទីរុករក ឧទាហរណ៍ នៅក្នុងអនុគមន៍ ``_ready()`` ផ្លូវអាចត្រឡប់ទទេ។ ក្នុងករណីនេះ អនុគមន៍ ``get_next_path_position()`` នឹងត្រឡប់ទីតាំងដូចគ្នានឹងមេ node របស់ភ្នាក់ងារ ហើយភ្នាក់ងារនឹងចាត់ទុកថាដល់ចុងផ្លូវហើយ។ នេះត្រូវបានដោះស្រាយដោយការហៅដោយពន្យារពេល (deferred call) ឬប្រើ callback ឧទាហរណ៍ រង់ចាំសញ្ញា navigation map changed។

- ភ្នាក់ងារជាប់គាំងរាំរវាងទីតាំងពីរ
    នេះជាធម្មតាបណ្តាលមកពីការធ្វើបច្ចុប្បន្នភាពផ្លូវញឹកញាប់ខ្លាំងរៀងរាល់ frame តែមួយ ទាំងដោយចេតនា ឬដោយចៃដន្យ (ឧទាហរណ៍ max path distance កំណត់ខ្លីពេក)។ ការរកផ្លូវត្រូវការរកទីតាំងដែលជិតបំផុតដែលមានសុពលភាពនៅលើ navigation mesh។ ប្រសិនបើផ្លូវថ្មីត្រូវបានស្នើសុំរៀងរាល់ frame តែមួយ ទីតាំងផ្លូវដំបូងអាចនឹងប្តូរទៅមុខ និងទៅក្រោយទីតាំងបច្ចុប្បន្នរបស់ភ្នាក់ងារជានិច្ច ដែលធ្វើឱ្យវារាំរវាងទីតាំងទាំងពីរ។

- ភ្នាក់ងារដើរថយក្រោយពេលខ្លះ
    ប្រសិនបើភ្នាក់ងារផ្លាស់ទីលឿនខ្លាំង វាអាចនឹងហួសការត្រួតពិនិត្យ path_desired_distance ដោយមិនបានបង្កើនលិបិក្រមផ្លូវឡើយ។ នេះអាចនាំឱ្យភ្នាក់ងារដើរថយក្រោយទៅរកចំណុចផ្លូវដែលឥឡូវនៅពីក្រោយវា រហូតដល់វាឆ្លងកាត់ការត្រួតពិនិត្យចម្ងាយដើម្បីបង្កើនលិបិក្រមផ្លូវ។ ការបង្កើនចម្ងាយដែលចង់បានឱ្យសមស្របសម្រាប់ល្បឿនភ្នាក់ងារ និងអត្រាធ្វើបច្ចុប្បន្នភាពរបស់អ្នកជាធម្មតាដោះស្រាយបញ្ហានេះ ក៏ដូចជាប្លង់ពហុកោណ navigation mesh ដែលមានតុល្យភាពជាងមុនដោយមិនមានគែមពហុកោណច្រើនពេកប្រមូលផ្តុំនៅក្នុងកន្លែងតូចៗ។

- ភ្នាក់ងារងាកក្រោយម្តងម្កាលសម្រាប់មួយ frame
    ដូចគ្នានឹងភ្នាក់ងារដែលជាប់គាំងរាំរវាងទីតាំងពីរដែរ នេះជាធម្មតាបណ្តាលមកពីការធ្វើបច្ចុប្បន្នភាពផ្លូវញឹកញាប់ខ្លាំងរៀងរាល់ frame តែមួយ។ អាស្រ័យលើប្លង់ navigation mesh របស់អ្នក និងជាពិសេសនៅពេលដែលភ្នាក់ងារត្រូវបានដាក់ដោយផ្ទាល់នៅលើគែម navigation mesh ឬការតភ្ជាប់គែម សូមរំពឹងថាទីតាំងផ្លូវពេលខ្លះនៅ "ពីក្រោយ" ទិសដៅបច្ចុប្បន្នរបស់តួអង្គរបស់អ្នកបន្តិច។ នេះកើតឡើងដោយសារបញ្ហាភាពជាក់លាក់ ហើយមិនអាចជៀសវាងបានជានិច្ចទេ។ នេះជាធម្មតាជាបញ្ហាដែលអាចមើលឃើញតែនៅពេលដែលតួអង្គត្រូវបានបង្វិលភ្លាមៗដើម្បីប្រឈមមុខនឹងទីតាំងផ្លូវបច្ចុប្បន្នប៉ុណ្ណោះ។

ការគេចវេះ NavigationAgent
---------------------------

ផ្នែកនេះពន្យល់ពីរបៀបប្រើប្រាស់ការគេចវេះរុករកជាក់លាក់ចំពោះ NavigationAgents។

ដើម្បីឱ្យ NavigationAgents ប្រើមុខងារគេចវេះ លក្ខណៈសម្បត្តិ ``avoidance_enabled`` ត្រូវតែកំណត់ទៅ ``true``។

.. image:: img/agent_avoidance_enabled.png

សញ្ញា ``velocity_computed`` នៃ node NavigationAgent ត្រូវតែភ្ជាប់ដើម្បីទទួលបានលទ្ធផលគណនាល្បឿនសុវត្ថិភាព។

.. image:: img/agent_safevelocity_signal.png

កំណត់ ``velocity`` នៃ node NavigationAgent នៅក្នុង ``_physics_process()`` ដើម្បីធ្វើបច្ចុប្បន្នភាពភ្នាក់ងារជាមួយល្បឿនបច្ចុប្បន្ននៃមេ node របស់ភ្នាក់ងារ។

ខណៈពេលដែលការគេចវេះត្រូវបានបើកនៅលើភ្នាក់ងារ វ៉ិចទ័រ ``safe_velocity`` នឹងត្រូវបានទទួលជាមួយសញ្ញា velocity_computed រៀងរាល់ physics frame។
វ៉ិចទ័រល្បឿននេះគួរតែត្រូវបានប្រើដើម្បីផ្លាស់ទីមេ node របស់ NavigationAgent ដើម្បីគេចវេះការប៉ះទង្គិចជាមួយភ្នាក់ងារដែលប្រើការគេចវេះផ្សេងទៀត ឬឧបសគ្គគេចវេះ។

.. note::

    មានតែភ្នាក់ងារផ្សេងទៀតនៅលើផែនទីដូចគ្នាដែលបានចុះឈ្មោះសម្រាប់ការគេចវេះដោយខ្លួនឯងប៉ុណ្ណោះ ទើបត្រូវបានពិចារណាក្នុងការគណនាការគេចវេះ។

.. note::

    NavigationAgent **ត្រូវតែ** ផ្គត់ផ្គង់ជាមួយគុណលក្ខណៈ ``target_position``
    ទោះបីជាអ្នកកំពុងប្រើភ្នាក់ងារសម្រាប់តែការគេចវេះក៏ដោយ។ បើមិនដូច្នេះទេ ``safe_velocity``
    ដែលទទួលបានពីសញ្ញា ``velocity_computed`` នឹងតែងតែជាវ៉ិចទ័រសូន្យជានិច្ច។

លក្ខណៈសម្បត្តិ NavigationAgent ខាងក្រោមពាក់ព័ន្ធនឹងការគេចវេះ៖

  - លក្ខណៈសម្បត្តិ ``height`` អាចប្រើបានតែក្នុង 3D ប៉ុណ្ណោះ។ កម្ពស់រួមជាមួយនឹងទីតាំងអ័ក្ស y សកលបច្ចុប្បន្នរបស់ភ្នាក់ងារកំណត់ទីតាំងបញ្ឈររបស់ភ្នាក់ងារនៅក្នុងការក្លែងធ្វើការគេចវេះ។ ភ្នាក់ងារដែលប្រើការគេចវេះ 2D នឹងមិនអើពើភ្នាក់ងារ ឬឧបសគ្គផ្សេងទៀតដែលនៅខាងក្រោម ឬខាងលើពួកវាដោយស្វ័យប្រវត្តិ។
  - លក្ខណៈសម្បត្តិ ``radius`` គ្រប់គ្រងកាំនៃរង្វង់គេចវេះ ឬស្វ៊ែរក្នុង 3D ជុំវិញភ្នាក់ងារ។ តំបន់នេះពិពណ៌នាអំពីតួខ្លួនភ្នាក់ងារ និងមិនមែនចម្ងាយបត់គេចវេះនោះទេ។
  - លក្ខណៈសម្បត្តិ ``neighbor_distance`` គ្រប់គ្រងកាំស្វែងរករបស់ភ្នាក់ងារនៅពេលស្វែងរកភ្នាក់ងារផ្សេងទៀតដែលគួរគេចវេះ។ តម្លៃទាបកាត់បន្ថយការចំណាយដំណើរការ។
  - លក្ខណៈសម្បត្តិ ``max_neighbors`` គ្រប់គ្រងថាតើភ្នាក់ងារផ្សេងទៀតប៉ុន្មានដែលត្រូវបានពិចារណាក្នុងការគណនាការគេចវេះ ប្រសិនបើពួកវាទាំងអស់មានកាំត្រួតស៊ីគ្នា។
    តម្លៃទាបកាត់បន្ថយការចំណាយដំណើរការ ប៉ុន្តែតម្លៃទាបពេកអាចបណ្តាលឱ្យភ្នាក់ងារមិនអើពើការគេចវេះ។
  - លក្ខណៈសម្បត្តិ ``time_horizon_agents`` និង ``time_horizon_obstacles`` គ្រប់គ្រងពេលវេលាទស្សន៍ទាយការគេចវេះសម្រាប់ភ្នាក់ងារ ឬឧបសគ្គផ្សេងទៀតគិតជាវិនាទី។ នៅពេលដែលភ្នាក់ងារគណនាល្បឿនសុវត្ថិភាពរបស់ពួកវា ពួកវាជ្រើសរើសល្បឿនដែលអាចរក្សាបានសម្រាប់ចំនួនវិនាទីនេះដោយមិនប៉ះទង្គិចជាមួយវត្ថុគេចវេះផ្សេងទៀត។ ពេលវេលាទស្សន៍ទាយគួរតែត្រូវបានរក្សាឱ្យទាបបំផុតតាមដែលអាចធ្វើទៅបាន ព្រោះភ្នាក់ងារនឹងបន្ថយល្បឿនរបស់ពួកវាដើម្បីជៀសវាងការប៉ះទង្គិចក្នុងរយៈពេលនោះ។
  - លក្ខណៈសម្បត្តិ ``max_speed`` គ្រប់គ្រងល្បឿនអតិបរមាដែលអនុញ្ញាតសម្រាប់ការគណនាការគេចវេះរបស់ភ្នាក់ងារ។
    ប្រសិនបើមេរបស់ភ្នាក់ងារផ្លាស់ទីលឿនជាងតម្លៃនេះ ``safe_velocity`` នៃការគេចវេះអាចនឹងមិនត្រឹមត្រូវគ្រប់គ្រាន់ដើម្បីជៀសវាងការប៉ះទង្គិចនោះទេ។
  - លក្ខណៈសម្បត្តិ ``use_3d_avoidance`` ប្តូរភ្នាក់ងាររវាងការគេចវេះ 2D (អ័ក្ស xz) និងការគេចវេះ 3D (អ័ក្ស xyz) នៅលើការធ្វើបច្ចុប្បន្នភាពបន្ទាប់។
    សូមចំណាំថាការគេចវេះ 2D និងការគេចវេះ 3D ដំណើរការនៅក្នុងការក្លែងធ្វើការគេចវេះដាច់ដោយឡែកពីគ្នា ដូច្នេះភ្នាក់ងារដែលបំបែករវាងពួកវាមិនប៉ះពាល់គ្នាទៅវិញទៅមកទេ។
  - លក្ខណៈសម្បត្តិ ``avoidance_layers`` និង ``avoidance_mask`` គឺជា bitmasks ស្រដៀងនឹងឧទាហរណ៍ physics layers។ ភ្នាក់ងារនឹងគេចវេះតែវត្ថុគេចវេះផ្សេងទៀតដែលនៅលើ avoidance layer ដែលត្រូវគ្នានឹងយ៉ាងហោចណាស់ប៊ីតមួយនៃ avoidance mask ផ្ទាល់ខ្លួនរបស់ពួកវា។
  - ``avoidance_priority`` ធ្វើឱ្យភ្នាក់ងារដែលមានអាទិភាពខ្ពស់ជាងមិនអើពើភ្នាក់ងារដែលមានអាទិភាពទាបជាង។ នេះអាចត្រូវបានប្រើដើម្បីផ្តល់ឱ្យភ្នាក់ងារមួយចំនួននូវសារៈសំខាន់បន្ថែមទៀតនៅក្នុងការក្លែងធ្វើការគេចវេះ ឧទាហរណ៍ តួអង្គ non-playable សំខាន់ៗ ដោយមិនចាំបាច់ផ្លាស់ប្តូរ avoidance layers ឬ mask ទាំងមូលរបស់ពួកវាជានិច្ចនោះទេ។


ការគេចវេះមាននៅក្នុងលំហផ្ទាល់ខ្លួនរបស់វា ហើយមិនមានព័ត៌មានពី navigation meshes ឬ physics collision ទេ។
នៅពីក្រោយឆាក ភ្នាក់ងារគេចវេះគ្រាន់តែជារង្វង់ដែលមានកាំខុសៗគ្នានៅលើប្លង់ 2D រាបស្មើ ឬស្វ៊ែរនៅក្នុងលំហ 3D ទទេ។
NavigationObstacles អាចត្រូវបានប្រើដើម្បីបន្ថែមការរឹតបន្តឹងបរិស្ថានមួយចំនួនទៅក្នុងការក្លែងធ្វើការគេចវេះ សូមមើល :ref:`doc_navigation_using_navigationobstacles`។

.. note::

    ការគេចវេះមិនប៉ះពាល់ដល់ការរកផ្លូវទេ។ វាគួរតែត្រូវបានមើលឃើញថាជាជម្រើសបន្ថែមសម្រាប់វត្ថុដែលផ្លាស់ទីឥតឈប់ឈរ ដែលមិនអាចត្រូវបាន (re)baked ទៅជា navigation mesh ប្រកបដោយប្រសិទ្ធភាព ដើម្បីផ្លាស់ទីជុំវិញពួកវា។

.. note::

    ការគេចវេះ RVO ធ្វើការសន្មត់ដោយប្រយោលអំពីឥរិយាបថភ្នាក់ងារធម្មជាតិ។ ឧទាហរណ៍ ថាភ្នាក់ងារផ្លាស់ទីនៅលើចំហៀងឆ្លងកាត់សមហេតុផលដែលអាចត្រូវបានកំណត់នៅពេលពួកគេជួបគ្នា។
    នេះមានន័យថាសេណារីយ៉ូសាកល្បងការគេចវេះដែលតឹងរ៉ឹងពេកនឹងបរាជ័យជាទូទៅ។ ឧទាហរណ៍ ភ្នាក់ងារដែលផ្លាស់ទីដោយផ្ទាល់ទល់មុខគ្នាជាមួយល្បឿនផ្ទុយគ្នាឥតខ្ចោះនឹងបរាជ័យ ព្រោះភ្នាក់ងារមិនអាចទទួលបានចំហៀងឆ្លងកាត់របស់ពួកវាដែលបានកំណត់នោះទេ។

ការប្រើប្រាស់លក្ខណៈសម្បត្តិ ``avoidance_enabled`` របស់ NavigationAgent គឺជាជម្រើសដែលពេញចិត្ត
ដើម្បីបិទ/បើកការគេចវេះ។ កូដសង្ខេបខាងក្រោមអាចត្រូវបានប្រើដើម្បី
បិទ/បើកការគេចវេះនៅលើភ្នាក់ងារ បង្កើត ឬលុប avoidance callbacks ឬប្តូររបៀបគេចវេះ។

.. tabs::
 .. code-tab:: gdscript 2D GDScript

    extends NavigationAgent2D

    func _ready() -> void:
        var agent: RID = get_rid()
        # Enable avoidance
        NavigationServer2D.agent_set_avoidance_enabled(agent, true)
        # Create avoidance callback
        NavigationServer2D.agent_set_avoidance_callback(agent, Callable(self, "_avoidance_done"))

        # Disable avoidance
        NavigationServer2D.agent_set_avoidance_enabled(agent, false)
        # Delete avoidance callback
        NavigationServer2D.agent_set_avoidance_callback(agent, Callable())

 .. code-tab:: csharp 2D C#

    using Godot;

    public partial class MyNavigationAgent2D : NavigationAgent2D
    {
        public override void _Ready()
        {
            Rid agent = GetRid();
            // Enable avoidance
            NavigationServer2D.AgentSetAvoidanceEnabled(agent, true);
            // Create avoidance callback
            NavigationServer2D.AgentSetAvoidanceCallback(agent, Callable.From(AvoidanceDone));

            // Disable avoidance
            NavigationServer2D.AgentSetAvoidanceEnabled(agent, false);
            //Delete avoidance callback
            NavigationServer2D.AgentSetAvoidanceCallback(agent, default);
        }

        private void AvoidanceDone() { }
    }

 .. code-tab:: gdscript 3D GDScript

    extends NavigationAgent3D

    func _ready() -> void:
        var agent: RID = get_rid()
        # Enable avoidance
        NavigationServer3D.agent_set_avoidance_enabled(agent, true)
        # Create avoidance callback
        NavigationServer3D.agent_set_avoidance_callback(agent, Callable(self, "_avoidance_done"))
        # Switch to 3D avoidance
        NavigationServer3D.agent_set_use_3d_avoidance(agent, true)

        # Disable avoidance
        NavigationServer3D.agent_set_avoidance_enabled(agent, false)
        # Delete avoidance callback
        NavigationServer3D.agent_set_avoidance_callback(agent, Callable())
        # Switch to 2D avoidance
        NavigationServer3D.agent_set_use_3d_avoidance(agent, false)

 .. code-tab:: csharp 3D C#

    using Godot;

    public partial class MyNavigationAgent3D : NavigationAgent3D
    {
        public override void _Ready()
        {
            Rid agent = GetRid();
            // Enable avoidance
            NavigationServer3D.AgentSetAvoidanceEnabled(agent, true);
            // Create avoidance callback
            NavigationServer3D.AgentSetAvoidanceCallback(agent, Callable.From(AvoidanceDone));
            // Switch to 3D avoidance
            NavigationServer3D.AgentSetUse3DAvoidance(agent, true);

            // Disable avoidance
            NavigationServer3D.AgentSetAvoidanceEnabled(agent, false);
            //Delete avoidance callback
            NavigationServer3D.AgentSetAvoidanceCallback(agent, default);
            // Switch to 2D avoidance
            NavigationServer3D.AgentSetUse3DAvoidance(agent, false);
        }

        private void AvoidanceDone() { }
    }

គំរូស្គ្រីប NavigationAgent
---------------------------

ផ្នែកខាងក្រោមផ្តល់នូវគំរូស្គ្រីបសម្រាប់ nodes ដែលប្រើជាទូទៅជាមួយ NavigationAgents។

.. tabs::

   .. tab:: 2D GDScript

      .. tabs::

         .. code-tab:: gdscript Node2D

            extends Node2D

            @export var movement_speed: float = 4.0
            @onready var navigation_agent: NavigationAgent2D = get_node("NavigationAgent2D")
            var movement_delta: float

            func _ready() -> void:
                navigation_agent.velocity_computed.connect(Callable(_on_velocity_computed))

            func set_movement_target(movement_target: Vector2):
                navigation_agent.set_target_position(movement_target)

            func _physics_process(delta):
                # Do not query when the map has never synchronized and is empty.
                if NavigationServer2D.map_get_iteration_id(navigation_agent.get_navigation_map()) == 0:
                    return
                if navigation_agent.is_navigation_finished():
                    return

                movement_delta = movement_speed * delta
                var next_path_position: Vector2 = navigation_agent.get_next_path_position()
                var new_velocity: Vector2 = global_position.direction_to(next_path_position) * movement_delta
                if navigation_agent.avoidance_enabled:
                    navigation_agent.set_velocity(new_velocity)
                else:
                    _on_velocity_computed(new_velocity)

            func _on_velocity_computed(safe_velocity: Vector2) -> void:
                global_position = global_position.move_toward(global_position + safe_velocity, movement_delta)

         .. code-tab:: gdscript CharacterBody2D

            extends CharacterBody2D

            @export var movement_speed: float = 4.0
            @onready var navigation_agent: NavigationAgent2D = get_node("NavigationAgent2D")

            func _ready() -> void:
                navigation_agent.velocity_computed.connect(Callable(_on_velocity_computed))

            func set_movement_target(movement_target: Vector2):
                navigation_agent.set_target_position(movement_target)

            func _physics_process(delta):
                # Do not query when the map has never synchronized and is empty.
                if NavigationServer2D.map_get_iteration_id(navigation_agent.get_navigation_map()) == 0:
                    return
                if navigation_agent.is_navigation_finished():
                    return

                var next_path_position: Vector2 = navigation_agent.get_next_path_position()
                var new_velocity: Vector2 = global_position.direction_to(next_path_position) * movement_speed
                if navigation_agent.avoidance_enabled:
                    navigation_agent.set_velocity(new_velocity)
                else:
                    _on_velocity_computed(new_velocity)

            func _on_velocity_computed(safe_velocity: Vector2):
                velocity = safe_velocity
                move_and_slide()

         .. code-tab:: gdscript RigidBody2D

            extends RigidBody2D

            @export var movement_speed: float = 4.0
            @onready var navigation_agent: NavigationAgent2D = get_node("NavigationAgent2D")

            func _ready() -> void:
                navigation_agent.velocity_computed.connect(Callable(_on_velocity_computed))

            func set_movement_target(movement_target: Vector2):
                navigation_agent.set_target_position(movement_target)

            func _physics_process(delta):
                # Do not query when the map has never synchronized and is empty.
                if NavigationServer2D.map_get_iteration_id(navigation_agent.get_navigation_map()) == 0:
                    return
                if navigation_agent.is_navigation_finished():
                    return

                var next_path_position: Vector2 = navigation_agent.get_next_path_position()
                var new_velocity: Vector2 = global_position.direction_to(next_path_position) * movement_speed
                if navigation_agent.avoidance_enabled:
                    navigation_agent.set_velocity(new_velocity)
                else:
                    _on_velocity_computed(new_velocity)

            func _on_velocity_computed(safe_velocity: Vector2):
                linear_velocity = safe_velocity

   .. tab:: 2D C#

      .. tabs::

         .. code-tab:: csharp Node2D

            using Godot;

            public partial class MyNode2D : Node2D
            {
                [Export]
                public float MovementSpeed { get; set; } = 4.0f;
                NavigationAgent2D _navigationAgent;
                private float _movementDelta;

                public override void _Ready()
                {
                    _navigationAgent = GetNode<NavigationAgent2D>("NavigationAgent2D");
                    _navigationAgent.VelocityComputed += OnVelocityComputed;
                }

                private void SetMovementTarget(Vector2 movementTarget)
                {
                    _navigationAgent.TargetPosition = movementTarget;
                }

                public override void _PhysicsProcess(double delta)
                {
                    // Do not query when the map has never synchronized and is empty.
                    if (NavigationServer2D.MapGetIterationId(_navigationAgent.GetNavigationMap()) == 0)
                    {
                        return;
                    }

                    if (_navigationAgent.IsNavigationFinished())
                    {
                        return;
                    }

                    _movementDelta = MovementSpeed * (float)delta;
                    Vector2 nextPathPosition = _navigationAgent.GetNextPathPosition();
                    Vector2 newVelocity = GlobalPosition.DirectionTo(nextPathPosition) * _movementDelta;
                    if (_navigationAgent.AvoidanceEnabled)
                    {
                        _navigationAgent.Velocity = newVelocity;
                    }
                    else
                    {
                        OnVelocityComputed(newVelocity);
                    }
                }

                private void OnVelocityComputed(Vector2 safeVelocity)
                {
                    GlobalPosition = GlobalPosition.MoveToward(GlobalPosition + safeVelocity, _movementDelta);
                }
            }

         .. code-tab:: csharp CharacterBody2D

            using Godot;

            public partial class MyCharacterBody2D : CharacterBody2D
            {
                [Export]
                public float MovementSpeed { get; set; } = 4.0f;
                NavigationAgent2D _navigationAgent;

                public override void _Ready()
                {
                    _navigationAgent = GetNode<NavigationAgent2D>("NavigationAgent2D");
                    _navigationAgent.VelocityComputed += OnVelocityComputed;
                }

                private void SetMovementTarget(Vector2 movementTarget)
                {
                    _navigationAgent.TargetPosition = movementTarget;
                }

                public override void _PhysicsProcess(double delta)
                {
                    // Do not query when the map has never synchronized and is empty.
                    if (NavigationServer2D.MapGetIterationId(_navigationAgent.GetNavigationMap()) == 0)
                    {
                        return;
                    }

                    if (_navigationAgent.IsNavigationFinished())
                    {
                        return;
                    }

                    Vector2 nextPathPosition = _navigationAgent.GetNextPathPosition();
                    Vector2 newVelocity = GlobalPosition.DirectionTo(nextPathPosition) * MovementSpeed;
                    if (_navigationAgent.AvoidanceEnabled)
                    {
                        _navigationAgent.Velocity = newVelocity;
                    }
                    else
                    {
                        OnVelocityComputed(newVelocity);
                    }
                }

                private void OnVelocityComputed(Vector2 safeVelocity)
                {
                    Velocity = safeVelocity;
                    MoveAndSlide();
                }
            }

         .. code-tab:: csharp RigidBody2D

            using Godot;

            public partial class MyRigidBody2D : RigidBody2D
            {
                [Export]
                public float MovementSpeed { get; set; } = 4.0f;
                NavigationAgent2D _navigationAgent;

                public override void _Ready()
                {
                    _navigationAgent = GetNode<NavigationAgent2D>("NavigationAgent2D");
                    _navigationAgent.VelocityComputed += OnVelocityComputed;
                }

                private void SetMovementTarget(Vector2 movementTarget)
                {
                    _navigationAgent.TargetPosition = movementTarget;
                }

                public override void _PhysicsProcess(double delta)
                {
                    // Do not query when the map has never synchronized and is empty.
                    if (NavigationServer2D.MapGetIterationId(_navigationAgent.GetNavigationMap()) == 0)
                    {
                        return;
                    }

                    if (_navigationAgent.IsNavigationFinished())
                    {
                        return;
                    }

                    Vector2 nextPathPosition = _navigationAgent.GetNextPathPosition();
                    Vector2 newVelocity = GlobalPosition.DirectionTo(nextPathPosition) * MovementSpeed;
                    if (_navigationAgent.AvoidanceEnabled)
                    {
                        _navigationAgent.Velocity = newVelocity;
                    }
                    else
                    {
                        OnVelocityComputed(newVelocity);
                    }
                }

                private void OnVelocityComputed(Vector2 safeVelocity)
                {
                    LinearVelocity = safeVelocity;
                }
            }

   .. tab:: 3D GDScript

      .. tabs::

         .. code-tab:: gdscript Node3D

            extends Node3D

            @export var movement_speed: float = 4.0
            @onready var navigation_agent: NavigationAgent3D = get_node("NavigationAgent3D")
            var physics_delta: float

            func _ready() -> void:
                navigation_agent.velocity_computed.connect(Callable(_on_velocity_computed))

            func set_movement_target(movement_target: Vector3):
                navigation_agent.set_target_position(movement_target)

            func _physics_process(delta):
                # Save the delta for use in _on_velocity_computed.
                physics_delta = delta
                # Do not query when the map has never synchronized and is empty.
                if NavigationServer3D.map_get_iteration_id(navigation_agent.get_navigation_map()) == 0:
                    return
                if navigation_agent.is_navigation_finished():
                    return

                var next_path_position: Vector3 = navigation_agent.get_next_path_position()
                var new_velocity: Vector3 = global_position.direction_to(next_path_position) * movement_speed
                if navigation_agent.avoidance_enabled:
                    navigation_agent.set_velocity(new_velocity)
                else:
                    _on_velocity_computed(new_velocity)

            func _on_velocity_computed(safe_velocity: Vector3) -> void:
                global_position = global_position.move_toward(global_position + safe_velocity, physics_delta * movement_speed)

         .. code-tab:: gdscript CharacterBody3D

            extends CharacterBody3D

            @export var movement_speed: float = 4.0
            @onready var navigation_agent: NavigationAgent3D = get_node("NavigationAgent3D")

            func _ready() -> void:
                navigation_agent.velocity_computed.connect(Callable(_on_velocity_computed))

            func set_movement_target(movement_target: Vector3):
                navigation_agent.set_target_position(movement_target)

            func _physics_process(delta):
                # Do not query when the map has never synchronized and is empty.
                if NavigationServer3D.map_get_iteration_id(navigation_agent.get_navigation_map()) == 0:
                    return
                if navigation_agent.is_navigation_finished():
                    return

                var next_path_position: Vector3 = navigation_agent.get_next_path_position()
                var new_velocity: Vector3 = global_position.direction_to(next_path_position) * movement_speed
                if navigation_agent.avoidance_enabled:
                    navigation_agent.set_velocity(new_velocity)
                else:
                    _on_velocity_computed(new_velocity)

            func _on_velocity_computed(safe_velocity: Vector3):
                velocity = safe_velocity
                move_and_slide()

         .. code-tab:: gdscript RigidBody3D

            extends RigidBody3D

            @export var movement_speed: float = 4.0
            @onready var navigation_agent: NavigationAgent3D = get_node("NavigationAgent3D")

            func _ready() -> void:
                navigation_agent.velocity_computed.connect(Callable(_on_velocity_computed))

            func set_movement_target(movement_target: Vector3):
                navigation_agent.set_target_position(movement_target)

            func _physics_process(delta):
                # Do not query when the map has never synchronized and is empty.
                if NavigationServer3D.map_get_iteration_id(navigation_agent.get_navigation_map()) == 0:
                    return
                if navigation_agent.is_navigation_finished():
                    return

                var next_path_position: Vector3 = navigation_agent.get_next_path_position()
                var new_velocity: Vector3 = global_position.direction_to(next_path_position) * movement_speed
                if navigation_agent.avoidance_enabled:
                    navigation_agent.set_velocity(new_velocity)
                else:
                    _on_velocity_computed(new_velocity)

            func _on_velocity_computed(safe_velocity: Vector3):
                linear_velocity = safe_velocity

   .. tab:: 3D C#

      .. tabs::

         .. code-tab:: csharp Node3D

            using Godot;

            public partial class MyNode3D : Node3D
            {
                [Export]
                public float MovementSpeed { get; set; } = 4.0f;
                NavigationAgent3D _navigationAgent;
                private float _movementDelta;

                public override void _Ready()
                {
                    _navigationAgent = GetNode<NavigationAgent3D>("NavigationAgent3D");
                    _navigationAgent.VelocityComputed += OnVelocityComputed;
                }

                private void SetMovementTarget(Vector3 movementTarget)
                {
                    _navigationAgent.TargetPosition = movementTarget;
                }

                public override void _PhysicsProcess(double delta)
                {
                    // Do not query when the map has never synchronized and is empty.
                    if (NavigationServer3D.MapGetIterationId(_navigationAgent.GetNavigationMap()) == 0)
                    {
                        return;
                    }

                    if (_navigationAgent.IsNavigationFinished())
                    {
                        return;
                    }

                    _movementDelta = MovementSpeed * (float)delta;
                    Vector3 nextPathPosition = _navigationAgent.GetNextPathPosition();
                    Vector3 newVelocity = GlobalPosition.DirectionTo(nextPathPosition) * _movementDelta;
                    if (_navigationAgent.AvoidanceEnabled)
                    {
                        _navigationAgent.Velocity = newVelocity;
                    }
                    else
                    {
                        OnVelocityComputed(newVelocity);
                    }
                }

                private void OnVelocityComputed(Vector3 safeVelocity)
                {
                    GlobalPosition = GlobalPosition.MoveToward(GlobalPosition + safeVelocity, _movementDelta);
                }
            }

         .. code-tab:: csharp CharacterBody3D

            using Godot;

            public partial class MyCharacterBody3D : CharacterBody3D
            {
                [Export]
                public float MovementSpeed { get; set; } = 4.0f;
                NavigationAgent3D _navigationAgent;

                public override void _Ready()
                {
                    _navigationAgent = GetNode<NavigationAgent3D>("NavigationAgent3D");
                    _navigationAgent.VelocityComputed += OnVelocityComputed;
                }

                private void SetMovementTarget(Vector3 movementTarget)
                {
                    _navigationAgent.TargetPosition = movementTarget;
                }

                public override void _PhysicsProcess(double delta)
                {
                    // Do not query when the map has never synchronized and is empty.
                    if (NavigationServer3D.MapGetIterationId(_navigationAgent.GetNavigationMap()) == 0)
                    {
                        return;
                    }

                    if (_navigationAgent.IsNavigationFinished())
                    {
                        return;
                    }

                    Vector3 nextPathPosition = _navigationAgent.GetNextPathPosition();
                    Vector3 newVelocity = GlobalPosition.DirectionTo(nextPathPosition) * MovementSpeed;
                    if (_navigationAgent.AvoidanceEnabled)
                    {
                        _navigationAgent.Velocity = newVelocity;
                    }
                    else
                    {
                        OnVelocityComputed(newVelocity);
                    }
                }

                private void OnVelocityComputed(Vector3 safeVelocity)
                {
                    Velocity = safeVelocity;
                    MoveAndSlide();
                }
            }

         .. code-tab:: csharp RigidBody3D

            using Godot;

            public partial class MyRigidBody3D : RigidBody3D
            {
                [Export]
                public float MovementSpeed { get; set; } = 4.0f;
                NavigationAgent3D _navigationAgent;

                public override void _Ready()
                {
                    _navigationAgent = GetNode<NavigationAgent3D>("NavigationAgent3D");
                    _navigationAgent.VelocityComputed += OnVelocityComputed;
                }

                private void SetMovementTarget(Vector3 movementTarget)
                {
                    _navigationAgent.TargetPosition = movementTarget;
                }

                public override void _PhysicsProcess(double delta)
                {
                    // Do not query when the map has never synchronized and is empty.
                    if (NavigationServer3D.MapGetIterationId(_navigationAgent.GetNavigationMap()) == 0)
                    {
                        return;
                    }

                    if (_navigationAgent.IsNavigationFinished())
                    {
                        return;
                    }

                    Vector3 nextPathPosition = _navigationAgent.GetNextPathPosition();
                    Vector3 newVelocity = GlobalPosition.DirectionTo(nextPathPosition) * MovementSpeed;
                    if (_navigationAgent.AvoidanceEnabled)
                    {
                        _navigationAgent.Velocity = newVelocity;
                    }
                    else
                    {
                        OnVelocityComputed(newVelocity);
                    }
                }

                private void OnVelocityComputed(Vector3 safeVelocity)
                {
                    LinearVelocity = safeVelocity;
                }
            }
