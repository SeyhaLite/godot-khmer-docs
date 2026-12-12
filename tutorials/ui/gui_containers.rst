.. _doc_gui_containers:

ការប្រើប្រាស់ Container
=======================

:ref:`យុថ្កា (Anchors) <doc_size_and_anchors>` គឺជាមធ្យោបាយដ៏មានប្រសិទ្ធភាពក្នុងការគ្រប់គ្រងសមាមាត្រទិដ្ឋភាពផ្សេងៗ សម្រាប់ការគ្រប់គ្រងគុណភាពបង្ហាញច្រើនជាមូលដ្ឋាននៅក្នុង GUI។

សម្រាប់ចំណុចប្រទាក់អ្នកប្រើប្រាស់ដែលស្មុគស្មាញជាងនេះ ពួកវាអាចក្លាយជាពិបាកប្រើ។

នេះជាករណីដែលកើតឡើងញឹកញាប់នៅក្នុងហ្គេម ដូចជា RPG, ការជជែកតាមអ៊ីនធឺណិត, ហ្គេមគ្រប់គ្រង (tycoons) ឬហ្គេមក្លែងធ្វើ (simulations)។ ករណីទូទៅមួយទៀតដែលអាចត្រូវការមុខងាររៀបចំប្លង់កម្រិតខ្ពស់ជាងនេះ គឺឧបករណ៍ក្នុងហ្គេម (ឬគ្រាន់តែជាឧបករណ៍ទូទៅ)។

ស្ថានភាពទាំងអស់នេះទាមទារចំណុចប្រទាក់អ្នកប្រើប្រាស់ដែលមានសមត្ថភាពខ្ពស់ដូចប្រព័ន្ធប្រតិបត្តិការ (OS) ជាមួយនឹងការរៀបចំប្លង់ និងការធ្វើទ្រង់ទ្រាយកម្រិតខ្ពស់។
សម្រាប់ការនេះ :ref:`Containers <class_container>` មានប្រយោជន៍ជាង។

ប្លង់ Container
---------------

Container ផ្តល់នូវថាមពលរៀបចំប្លង់យ៉ាងច្រើន (ជាឧទាហរណ៍ ចំណុចប្រទាក់អ្នកប្រើប្រាស់របស់កម្មវិធីកែសម្រួល Godot ត្រូវបានធ្វើឡើងទាំងស្រុងដោយប្រើពួកវា)៖

   .. image:: img/godot_containers.png

នៅពេលប្រើណូដដែលក្លាយមកពី :ref:`Container <class_Container>` រាល់ណូដកូន :ref:`Control <class_Control>` ទាំងអស់នឹងបោះបង់សមត្ថភាពកំណត់ទីតាំងដោយខ្លួនឯង។ នេះមានន័យថា *Container* នឹងគ្រប់គ្រងទីតាំងរបស់ពួកវា ហើយការព្យាយាមកែប្រែណូដទាំងនេះដោយដៃណាមួយនឹងត្រូវបានព្រងើយកន្តើយ ឬគ្មានសុពលភាពនៅពេលក្រោយដែលមេរបស់វាត្រូវបានប្តូរទំហំ។

ស្រដៀងគ្នានេះដែរ នៅពេលណូដដែលក្លាយមកពី *Container* ត្រូវបានប្តូរទំហំ កូនទាំងអស់របស់វានឹងត្រូវបានរៀបចំទីតាំងឡើងវិញតាមវា ជាមួយនឹងឥរិយាបថផ្អែកលើប្រភេទ container ដែលបានប្រើ៖

   .. image:: img/container_example.gif

ឧទាហរណ៍នៃ *HBoxContainer* ដែលប្តូរទំហំប៊ូតុងកូន។

ភាពខ្លាំងពិតប្រាកដនៃ container គឺថាពួកវាអាចត្រូវបានដាក់បញ្ចូលក្នុងគ្នា (ជាណូដ) ដែលអនុញ្ញាតឱ្យបង្កើតប្លង់ស្មុគស្មាញខ្លាំងដែលអាចប្តូរទំហំបានយ៉ាងងាយស្រួល។

ជម្រើសកំណត់ទំហំ
-----------------

នៅពេលបន្ថែមណូដទៅក្នុង container របៀបដែល container ចាត់ចែងកូននីមួយៗគឺអាស្រ័យជាចម្បងលើ *ជម្រើសកំណត់ទំហំ container* (container sizing options) របស់ពួកវា។ ជម្រើសទាំងនេះអាចរកបានដោយពិនិត្យមើលប្លង់នៃ *Control* ណាមួយដែលជាកូនរបស់ *Container*។

   .. image:: img/container_sizing_options.webp

ជម្រើសកំណត់ទំហំគឺឯករាជ្យសម្រាប់ការកំណត់ទំហំបញ្ឈរ និងផ្ដេក ហើយមិនមែនគ្រប់ container ទាំងអស់សុទ្ធតែប្រើវានោះទេ (ប៉ុន្តែភាគច្រើនប្រើ)៖

* **Fill**: ធានាថា control *បំពេញ* តំបន់ដែលបានកំណត់នៅក្នុង container។ មិនថា control *ពង្រីក* (expands) ឬអត់នោះទេ (សូមមើលខាងក្រោម) វានឹង *បំពេញ* តំបន់ដែលបានកំណត់តែនៅពេលដែលជម្រើសនេះត្រូវបានបើកប៉ុណ្ណោះ (វាត្រូវបានបើកតាមលំនាំដើម)។
* **Expand**: ព្យាយាមប្រើទំហំទំនេរឱ្យបានច្រើនបំផុតតាមដែលអាចធ្វើទៅបាននៅក្នុង container មេ (ក្នុងអ័ក្សនីមួយៗ)។
  Control ដែលមិនពង្រីកនឹងត្រូវបានរុញចេញដោយ control ដែលពង្រីក។ រវាង control ដែលពង្រីក ចំនួនទំហំដែលពួកវាដណ្តើមយកពីគ្នាត្រូវបានកំណត់ដោយ *Stretch Ratio* (សូមមើលខាងក្រោម)។
  ជម្រើសនេះមានតែនៅពេលដែល Container មេជាប្រភេទត្រឹមត្រូវប៉ុណ្ណោះ ឧទាហរណ៍ *HBoxContainer* មានជម្រើសនេះសម្រាប់ការកំណត់ទំហំផ្ដេក។
* **Shrink Begin** នៅពេលពង្រីក សូមព្យាយាមនៅផ្នែកខាងឆ្វេង ឬខាងលើនៃតំបន់ដែលបានពង្រីក។
* **Shrink Center** នៅពេលពង្រីក សូមព្យាយាមនៅចំកណ្តាលនៃតំបន់ដែលបានពង្រីក។
* **Shrink End** នៅពេលពង្រីក សូមព្យាយាមនៅផ្នែកខាងស្តាំ ឬខាងក្រោមនៃតំបន់ដែលបានពង្រីក។
* **Stretch Ratio**: សមាមាត្រនៃចំនួនទំហំទំនេរដែល control ដែលបានពង្រីកយកទៅប្រើធៀបនឹងគ្នាទៅវិញទៅមក។ Control ដែលមានតម្លៃ "2" នឹងយកទំហំទំនេរច្រើនជាង control ដែលមានតម្លៃ "1" ទ្វេដង។

វាត្រូវបានណែនាំឱ្យសាកល្បងទង់ (flags) ទាំងនេះ និង container ផ្សេងៗគ្នា ដើម្បីយល់កាន់តែច្បាស់អំពីរបៀបដែលពួកវាដំណើរការ។

ប្រភេទ Container
----------------

Godot ផ្តល់ជូននូវប្រភេទ container ជាច្រើនដែលមានស្រាប់ ព្រោះពួកវាបម្រើគោលបំណងផ្សេងៗគ្នា៖

Box Containers
~~~~~~~~~~~~~~

រៀបចំ control កូនតាមបញ្ឈរ ឬផ្ដេក (តាមរយៈ :ref:`HBoxContainer <class_HBoxContainer>` និង :ref:`VBoxContainer <class_VBoxContainer>`)។ នៅទិសផ្ទុយពីទិសដៅដែលបានកំណត់ (ដូចជាបញ្ឈរសម្រាប់ container ផ្ដេក) វាគ្រាន់តែពង្រីកកូនប៉ុណ្ណោះ។

   .. image:: img/containers_box.png

Container ទាំងនេះប្រើប្រាស់លក្ខណៈសម្បត្តិ *Stretch Ratio* សម្រាប់កូនដែលបានកំណត់ទង់ *Expand*។

Grid Container
~~~~~~~~~~~~~~

រៀបចំ control កូនក្នុងប្លង់ក្រឡាចត្រង្គ (តាមរយៈ :ref:`GridContainer <class_GridContainer>` ចំនួនជួរឈរត្រូវតែបញ្ជាក់)។ ប្រើទាំងទង់ពង្រីកបញ្ឈរ និងផ្ដេក។

   .. image:: img/containers_grid.png

Margin Container
~~~~~~~~~~~~~~~~

Control កូនត្រូវបានពង្រីកឆ្ពោះទៅរកព្រំដែននៃ control នេះ (តាមរយៈ :ref:`MarginContainer <class_MarginContainer>`)។ គម្លាតខាងក្នុង (Padding) នឹងត្រូវបានបន្ថែមនៅលើរឹម (margins) អាស្រ័យលើការកំណត់រចនាសម្ព័ន្ធ theme។

   .. image:: img/containers_margin.png

ម្តងទៀត សូមចងចាំថារឹមគឺជាតម្លៃ *Theme* ដូច្នេះពួកវាត្រូវការកែសម្រួលពីផ្នែក constants overrides នៃ control នីមួយៗ៖

   .. image:: img/containers_margin_constants.png

Tab Container
~~~~~~~~~~~~~

អនុញ្ញាតឱ្យអ្នកដាក់ control កូនជាច្រើនត្រួតលើគ្នា (តាមរយៈ :ref:`TabContainer <class_TabContainer>`) ដោយបង្ហាញតែ control *បច្ចុប្បន្ន* ប៉ុណ្ណោះ។

   .. image:: img/containers_tab.png

ការផ្លាស់ប្តូរ control *បច្ចុប្បន្ន* ត្រូវបានធ្វើឡើងតាមរយៈផ្ទាំង (tabs) ដែលស្ថិតនៅផ្នែកខាងលើនៃ container ដោយការចុច៖

   .. image:: img/containers_tab_click.gif

ចំណងជើងត្រូវបានបង្កើតចេញពីឈ្មោះណូដតាមលំនាំដើម (ទោះបីជាពួកវាអាចត្រូវបាន override តាមរយៈ API របស់ *TabContainer* ក៏ដោយ)។

ការកំណត់ដូចជាទីតាំងផ្ទាំង និង *StyleBox* អាចត្រូវបានកែប្រែនៅក្នុង theme overrides របស់ *TabContainer*។

Split Container
~~~~~~~~~~~~~~~

រៀបចំ control កូនតាមបញ្ឈរ ឬផ្ដេក ហើយបង្កើតរបារទាញ (grabbers) នៅចន្លោះពួកវា (តាមរយៈ :ref:`HSplitContainer <class_HSplitContainer>` និង :ref:`VSplitContainer <class_VSplitContainer>`)។
គោរពទាំងទង់ពង្រីកផ្ដេក និងបញ្ឈរ ក៏ដូចជា *Stretch Ratio* ផងដែរ។

   .. image:: img/containers_split.png

របារទាញអាចត្រូវបានអូសទៅវិញទៅមក ដើម្បីផ្លាស់ប្តូរទំនាក់ទំនងទំហំរវាងកូន៖

   .. image:: img/containers_split_drag.gif


PanelContainer
~~~~~~~~~~~~~~

Container ដែលគូរ *StyleBox* បន្ទាប់មកពង្រីកកូនឱ្យគ្របដណ្តប់លើតំបន់ទាំងមូលរបស់វា (តាមរយៈ :ref:`PanelContainer <class_PanelContainer>` ដោយគោរពតាមរឹមរបស់ *StyleBox*)។
វាគោរពទាំងជម្រើសកំណត់ទំហំផ្ដេក និងបញ្ឈរ។

   .. image:: img/containers_panel.png

Container នេះមានប្រយោជន៍ជា control កម្រិតកំពូល ឬគ្រាន់តែដើម្បីបន្ថែមផ្ទៃខាងក្រោយផ្ទាល់ខ្លួនទៅផ្នែកនានានៃប្លង់។

FoldableContainer
~~~~~~~~~~~~~~~~~

Container ដែលអាចពង្រីក/បង្រួមបាន (តាមរយៈ :ref:`FoldableContainer <class_FoldableContainer>`)។
Control កូនត្រូវបានលាក់នៅពេលវាត្រូវបានបង្រួម។

ScrollContainer
~~~~~~~~~~~~~~~

ទទួលយកណូដកូនតែមួយ។ ប្រសិនបើណូដកូនធំជាង container របាររមូរនឹងត្រូវបានបន្ថែមដើម្បីអនុញ្ញាតឱ្យរំកិលណូដទៅវិញទៅមក (តាមរយៈ :ref:`ScrollContainer <class_ScrollContainer>`)។ ទាំងជម្រើសទំហំបញ្ឈរ និងផ្ដេកត្រូវបានគោរព ហើយឥរិយាបថអាចត្រូវបានបើក ឬបិទតាមអ័ក្សនីមួយៗនៅក្នុងលក្ខណៈសម្បត្តិ។

   .. image:: img/containers_scroll.png

កង់ម៉ៅស៍ និងការអូសដោយប៉ះ (នៅពេលមានមុខងារប៉ះ) ក៏ជាវិធីត្រឹមត្រូវក្នុងការរំកិល control កូនផងដែរ។

   .. image:: img/containers_center_pan.gif

ដូចក្នុងឧទាហរណ៍ខាងលើ មធ្យោបាយទូទៅបំផុតមួយក្នុងការប្រើ container នេះគឺប្រើរួមជាមួយ *VBoxContainer* ជាកូន។

AspectRatioContainer
~~~~~~~~~~~~~~~~~~~~

ប្រភេទ container ដែលរៀបចំ control កូនរបស់វាតាមរបៀបដែលរក្សាសមាមាត្ររបស់ពួកវាដោយស្វ័យប្រវត្តិ នៅពេល container ត្រូវបានប្តូរទំហំ (តាមរយៈ :ref:`AspectRatioContainer <class_AspectRatioContainer>`)។
វាមានរបៀបទាញសន្ធឹង (stretch modes) ច្រើន ដែលផ្តល់ជម្រើសសម្រាប់កែសម្រួលទំហំរបស់ control កូនធៀបនឹង container៖
**Width Controls Height**, **Height Controls Width**, **Fit** និង **Cover**។

   .. image:: img/containers_aspectratio.webp

វាមានប្រយោជន៍នៅពេលអ្នកមាន container ដែលត្រូវការភាពបត់បែន និងឆ្លើយតបទៅនឹងទំហំអេក្រង់ផ្សេងៗគ្នា ហើយអ្នកចង់ឱ្យធាតុកូនផ្លាស់ប្តូរទំហំតាមសមាមាត្រដោយមិនបាត់បង់រូបរាងដើមរបស់ពួកវា។

   .. image:: img/containers_aspectratio_drag.webp

FlowContainer
~~~~~~~~~~~~~

FlowContainer គឺជា container ដែលរៀបចំ control កូនរបស់វាតាមផ្ដេក ឬបញ្ឈរ (តាមរយៈ :ref:`HFlowContainer <class_HFlowContainer>` និងតាមរយៈ :ref:`VFlowContainer <class_VFlowContainer>`)។
នៅពេលទំហំទំនេរអស់ វានឹងបត់កូនទៅបន្ទាត់ ឬជួរឈរបន្ទាប់ ស្រដៀងនឹងរបៀបដែលអត្ថបទបត់ចុះបន្ទាត់នៅក្នុងសៀវភៅ។


   .. image:: img/containers_hflow.webp

វាមានប្រយោជន៍សម្រាប់ការបង្កើតប្លង់ដែលអាចបត់បែនបាន ដែល control កូនកែសម្រួលដោយស្វ័យប្រវត្តិទៅតាមទំហំទំនេរដោយមិនជាន់លើគ្នា។

   .. image:: img/containers_hflow_drag.webp

CenterContainer
~~~~~~~~~~~~~~~

CenterContainer គឺជា container ដែលរក្សា control កូនទាំងអស់របស់វាឱ្យនៅចំកណ្តាលនៅក្នុងវាដោយស្វ័យប្រវត្តិ តាមទំហំអប្បបរមារបស់ពួកវា។
វាធានាថា control កូនតែងតែតម្រឹមទៅចំកណ្តាល ដែលធ្វើឱ្យវាកាន់តែងាយស្រួលក្នុងការបង្កើតប្លង់នៅចំកណ្តាលដោយមិនបាច់កំណត់ទីតាំងដោយដៃ (តាមរយៈ :ref:`CenterContainer <class_CenterContainer>`)។

   .. image:: img/containers_center.webp

   .. image:: img/containers_center_drag.webp

SubViewportContainer
~~~~~~~~~~~~~~~~~~~~

នេះគឺជា control ពិសេសមួយដែលនឹងទទួលយកតែណូដ *Viewport* មួយប៉ុណ្ណោះជាកូន ហើយវានឹងបង្ហាញវាដូចជាវាជារូបភាពមួយ (តាមរយៈ :ref:`SubViewportContainer <class_SubViewportContainer>`)។

ការបង្កើត Container ផ្ទាល់ខ្លួន
---------------------------------

វាអាចទៅរួចក្នុងការបង្កើត container ផ្ទាល់ខ្លួនដោយប្រើស្គ្រីប។
នេះគឺជាឧទាហរណ៍នៃ container ដែលដាក់កូនឱ្យសមនឹងទំហំរបស់វា៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Container

    func _notification(what):
        if what == NOTIFICATION_SORT_CHILDREN:
            # Must re-sort the children
            for c in get_children():
                # Fit to own size
                fit_child_in_rect(c, Rect2(Vector2(), size))

    func set_some_setting():
        # Some setting changed, ask for children re-sort.
        queue_sort()

 .. code-tab:: csharp

    using Godot;

    public partial class CustomContainer : Container
    {
        public override void _Notification(int what)
        {
            if (what == NotificationSortChildren)
            {
                // Must re-sort the children
                foreach (Control c in GetChildren())
                {
                    // Fit to own size
                    FitChildInRect(c, new Rect2(new Vector2(), Size));
                }
            }
        }

        public void SetSomeSetting()
        {
            // Some setting changed, ask for children re-sort.
            QueueSort();
        }
    }
