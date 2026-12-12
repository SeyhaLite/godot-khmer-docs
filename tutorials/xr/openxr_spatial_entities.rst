.. _doc_openxr_spatial_entities:

អង្គធាតុលំហ OpenXR (OpenXR spatial entities)
============================================

សម្រាប់កម្មវិធី augmented reality (AR) គ្រប់ប្រភេទ អ្នកត្រូវការចូលប្រើព័ត៌មានពិភពពិត និងអាចតាមដានទីតាំងក្នុងពិភពពិតបាន។ API អង្គធាតុលំហ (spatial entities) របស់ OpenXR ត្រូវបានបង្កើតឡើងសម្រាប់គោលបំណងនេះតែម្តង។

វាមានការរចនាបែបម៉ូឌុលយ៉ាងខ្លាំង។ ផ្នែកស្នូលនៃ API កំណត់អំពីរបៀបដែលអង្គធាតុពិភពពិតត្រូវបានរៀបចំរចនាសម្ព័ន្ធ របៀបស្វែងរកពួកវា និងរបៀបរក្សាទុក និងចូលប្រើព័ត៌មានអំពីពួកវា។

ផ្នែកបន្ថែម (extensions) ជាច្រើនត្រូវបានបន្ថែមពីលើ ដែលអនុវត្តប្រព័ន្ធជាក់លាក់នានា ដូចជាការតាមដានសញ្ញាសម្គាល់ (marker tracking) ការតាមដានផ្ទៃរាបស្មើ (plane tracking) និងទីតាំងយុថ្កា (anchors)។ ទាំងនេះត្រូវបានគេហៅថា សមត្ថភាពលំហ (spatial capabilities)។

អង្គធាតុនីមួយៗដែលប្រព័ន្ធអាចគ្រប់គ្រងបាន ត្រូវបានបំបែកជាសមាសភាគតូចៗ ដែលធ្វើឱ្យងាយស្រួលក្នុងការពង្រីកប្រព័ន្ធ និងបន្ថែមសមត្ថភាពថ្មីៗ។

ក្រុមហ៊ុនផលិត (vendors) មានលទ្ធភាពអនុវត្ត និងបង្ហាញសមត្ថភាព និងប្រភេទសមាសភាគបន្ថែម ដែលអាចប្រើជាមួយ API ស្នូល។ សម្រាប់ Godot ការអនុវត្តទាំងនេះអាចធ្វើឡើងនៅក្នុង extensions។ ទោះជាយ៉ាងណាក៏ដោយ ការអនុវត្តទាំងនេះមិនស្ថិតនៅក្នុងវិសាលភាពនៃសៀវភៅណែនាំនេះទេ។

ជាចុងក្រោយ វាជាការសំខាន់ក្នុងការកត់សម្គាល់ថា ប្រព័ន្ធអង្គធាតុលំហប្រើប្រាស់អនុគមន៍អសមកាល (asynchronous functions)។ នេះមានន័យថា អ្នកអាចចាប់ផ្តើមដំណើរការមួយ ហើយទទួលបានការជូនដំណឹងនៅពេលវាបញ្ចប់នៅពេលក្រោយ។

ការដំឡើង (Setup)
-----------------

ដើម្បីប្រើប្រាស់អង្គធាតុលំហ អ្នកត្រូវបើកការកំណត់គម្រោង (project settings) ដែលពាក់ព័ន្ធ។
អ្នកអាចរកឃើញការកំណត់ទាំងនេះនៅក្នុងផ្នែក OpenXR៖

.. image:: img/openxr_spatial_entities_project_settings.webp

.. list-table:: ការកំណត់អង្គធាតុលំហ
   :header-rows: 1

   * - ការកំណត់
     - ការពិពណ៌នា
   * - Enabled
     - បើកដំណើរការផ្នែកស្នូលនៃប្រព័ន្ធអង្គធាតុលំហ។ ការកំណត់នេះត្រូវតែបើក ដើម្បីឱ្យប្រព័ន្ធអង្គធាតុលំហណាមួយអាចដំណើរការបាន។
   * - Enable spatial anchors
     - បើកដំណើរការសមត្ថភាព spatial anchors ដែលអនុញ្ញាតឱ្យបង្កើត និងតាមដាន spatial anchors។
   * - Enable persistent anchors
     - បើកដំណើរការលទ្ធភាពក្នុងការធ្វើឱ្យ spatial anchors មានលក្ខណៈអចិន្ត្រៃយ៍ (persistent)។ នេះមានន័យថា ទីតាំងរបស់ពួកវាត្រូវបានរក្សាទុក ហើយអាចទាញយកមកប្រើវិញបាននៅក្នុងវគ្គ (sessions) បន្តបន្ទាប់។
   * - Enable built-in anchor detection
     - បើកដំណើរការតក្កវិជ្ជាចាប់សញ្ញា anchor ដែលភ្ជាប់មកជាមួយស្រាប់របស់យើង វានឹងទាញយក persistent anchors ដោយស្វ័យប្រវត្តិ និងកែសម្រួលទីតាំងរបស់ anchors នៅពេលការតាមដានត្រូវបានធ្វើបច្ចុប្បន្នភាព។
   * - Enable plane tracking
     - បើកដំណើរការសមត្ថភាព plane tracking ដែលអនុញ្ញាតឱ្យចាប់យកផ្ទៃនានា ដូចជាកម្រាលឥដ្ឋ ជញ្ជាំង ពិដាន និងតុ។
   * - Enable built-in plane detection
     - បើកដំណើរការតក្កវិជ្ជាចាប់សញ្ញាផ្ទៃរាបស្មើដែលភ្ជាប់មកជាមួយស្រាប់របស់យើង វានឹងឆ្លើយតបដោយស្វ័យប្រវត្តិនៅពេលមានទិន្នន័យផ្ទៃរាបស្មើថ្មី។
   * - Enable marker tracking
     - បើកដំណើរការសមត្ថភាព marker tracking ដែលអនុញ្ញាតឱ្យចាប់សញ្ញាសម្គាល់នានា ដូចជាកូដ QR, Aruco markers និង April tags។
   * - Enable built-in marker tracking
     - បើកដំណើរការតក្កវិជ្ជាចាប់សញ្ញាសម្គាល់ដែលភ្ជាប់មកជាមួយស្រាប់របស់យើង វានឹងឆ្លើយតបដោយស្វ័យប្រវត្តិនៅពេលរកឃើញសញ្ញាសម្គាល់ថ្មី ឬនៅពេលសញ្ញាសម្គាល់ត្រូវបានផ្លាស់ទីជុំវិញលំហរបស់អ្នកលេង។

.. note::

    សូមកត់សម្គាល់ថា ឧបករណ៍ XR ផ្សេងៗក៏តម្រូវឱ្យកំណត់ទង់សិទ្ធិអនុញ្ញាត (permission flags) ផងដែរ។ ការកំណត់ទាំងនេះចាំបាច់ត្រូវបើកនៅក្នុងការកំណត់ export preset។

ការបើកសមត្ថភាពផ្សេងៗនឹងធ្វើឱ្យ APIs របស់ OpenXR ដែលពាក់ព័ន្ធដំណើរការ ប៉ុន្តែត្រូវការតក្កវិជ្ជាបន្ថែមដើម្បីធ្វើអន្តរកម្មជាមួយទិន្នន័យនេះ។
សម្រាប់ប្រព័ន្ធស្នូលនីមួយៗ យើងមានតក្កវិជ្ជាភ្ជាប់មកជាមួយស្រាប់ដែលអាចបើកឱ្យធ្វើការនេះជំនួសអ្នកបាន។

ជាដំបូង យើងនឹងពិភាក្សាអំពីប្រព័ន្ធអង្គធាតុលំហដោយសន្មតថាតក្កវិជ្ជាភ្ជាប់មកជាមួយស្រាប់ត្រូវបានបើក។
បន្ទាប់មក យើងនឹងពិនិត្យមើល APIs មូលដ្ឋាន និងរបៀបដែលអ្នកអាចអនុវត្តវាដោយខ្លួនឯង ប៉ុន្តែគួរកត់សម្គាល់ថា ការធ្វើបែបនេះច្រើនតែលើសពីតម្រូវការ ហើយ APIs មូលដ្ឋានទាំងនោះភាគច្រើនត្រូវបានបង្ហាញឡើងដើម្បីអនុញ្ញាតឱ្យកម្មវិធីបន្ថែម GDExtension អនុវត្តសមត្ថភាពបន្ថែមប៉ុណ្ណោះ។

ការបង្កើត spatial manager របស់យើង
-----------------------------------

នៅពេលអង្គធាតុលំហត្រូវបានចាប់បាន ឬបង្កើតឡើង វត្ថុ
:ref:`OpenXRSpatialEntityTracker<class_OpenXRSpatialEntityTracker>`
មួយត្រូវបានបង្កើត (instantiated) និងចុះឈ្មោះជាមួយ :ref:`XRServer<class_XRServer>`។

ប្រភេទអង្គធាតុលំហនីមួយៗនឹងអនុវត្ត subclass ផ្ទាល់ខ្លួនរបស់វា ដូច្នេះហើយយើងអាចឆ្លើយតបខុសៗគ្នាចំពោះប្រភេទអង្គធាតុនីមួយៗ។

ជាទូទៅ យើងនឹងបង្កើត subscenes ផ្សេងៗគ្នាសម្រាប់ប្រភេទអង្គធាតុនីមួយៗ។
ដោយសារវត្ថុ tracker អាចប្រើជាមួយ nodes :ref:`XRAnchor3D<class_XRAnchor3D>` បាន subscenes ទាំងនេះគួរតែមាន node ប្រភេទនោះជា root node របស់វា។

entity trackers ទាំងអស់នឹងបង្ហាញទីតាំងរបស់ពួកវាតាមរយៈ pose ``default``។

យើងអាចធ្វើស្វ័យប្រវត្តិកម្មការបង្កើត subscenes ទាំងនេះ និងបន្ថែមពួកវាទៅក្នុង scene tree របស់យើង ដោយបង្កើតវត្ថុ manager មួយ។ ដោយសារទីតាំងទាំងអស់ស្ថិតនៅជា local ធៀបនឹង node :ref:`XROrigin3D<class_XROrigin3D>` យើងគួរតែបង្កើត manager របស់យើងជា child node នៃ origin node របស់យើង។

ខាងក្រោមនេះគឺជាមូលដ្ឋាននៃ script ដែលអនុវត្តតក្កវិជ្ជា manager របស់យើង៖

.. code-block:: gdscript

    class_name SpatialEntitiesManager
    extends Node3D

    ## Signals a new spatial entity node was added.
    signal added_spatial_entity(node: XRNode3D)

    ## Signals a spatial entity node is about to be removed.
    signal removed_spatial_entity(node: XRNode3D)

    ## Scene to instantiate for spatial anchor entities.
    @export var spatial_anchor_scene: PackedScene

    ## Scene to instantiate for plane tracking spatial entities.
    @export var plane_tracker_scene: PackedScene

    ## Scene to instantiate for marker tracking spatial entities.
    @export var marker_tracker_scene: PackedScene

    # Trackers we manage nodes for.
    var _managed_nodes: Dictionary[XRTracker, XRAnchor3D]

    # Enter tree is called whenever our node is added to our scene.
    func _enter_tree():
        # Connect to signals that inform us about tracker changes.
        XRServer.tracker_added.connect(_on_tracker_added)
        XRServer.tracker_updated.connect(_on_tracker_updated)
        XRServer.tracker_removed.connect(_on_tracker_removed)

        # Set up existing trackers.
        var trackers : Dictionary = XRServer.get_trackers(XRServer.TRACKER_ANCHOR)
        for tracker_name in trackers:
            var tracker: XRTracker = trackers[tracker_name]
            if tracker and tracker is OpenXRSpatialEntityTracker:
                _add_tracker(tracker)


    # Exit tree is called whenever our node is removed from our scene.
    func _exit_tree():
        # Clean up our signals.
        XRServer.tracker_added.disconnect(_on_tracker_added)
        XRServer.tracker_updated.disconnect(_on_tracker_updated)
        XRServer.tracker_removed.disconnect(_on_tracker_removed)

        # Clean up trackers.
        for tracker in _managed_nodes:
            removed_spatial_entity.emit(_managed_nodes[tracker])
            remove_child(_managed_nodes[tracker])
            _managed_nodes[tracker].queue_free()

        _managed_nodes.clear()


    # See if this tracker should be managed by us and add it.
    func _add_tracker(tracker: OpenXRSpatialEntityTracker):
        var new_node: XRAnchor3D

        if _managed_nodes.has(tracker):
            # Already being managed by us!
            return

        if tracker is OpenXRAnchorTracker:
            # Note: Generally spatial anchors are controlled by the developer and
            # are unlikely to be handled by our manager.
            # But just for completeness we'll add it in.
            if spatial_anchor_scene:
                var new_scene = spatial_anchor_scene.instantiate()
                if new_scene is XRAnchor3D:
                    new_node = new_scene
                else:
                    push_error("Spatial anchor scene doesn't have an XRAnchor3D as a root node and can't be used!")
                    new_scene.free()
        elif tracker is OpenXRPlaneTracker:
            if plane_tracker_scene:
                var new_scene = plane_tracker_scene.instantiate()
                if new_scene is XRAnchor3D:
                    new_node = new_scene
                else:
                    push_error("Plane tracking scene doesn't have an XRAnchor3D as a root node and can't be used!")
                    new_scene.free()
        elif tracker is OpenXRMarkerTracker:
            if marker_tracker_scene:
                var new_scene = marker_tracker_scene.instantiate()
                if new_scene is XRAnchor3D:
                    new_node = new_scene
                else:
                    push_error("Marker tracking scene doesn't have an XRAnchor3D as a root node and can't be used!")
                    new_scene.free()
        else:
            # Type of spatial entity tracker we're not supporting?
            push_warning("OpenXR Spatial Entities: Unsupported anchor tracker " + tracker.get_name() + " of type " + tracker.get_class())

        if not new_node:
            # No scene defined or able to be instantiated? We're done!
            return

        # Set up and add to our scene.
        new_node.tracker = tracker.name
        new_node.pose = "default"
        _managed_nodes[tracker] = new_node
        add_child(new_node)

        added_spatial_entity.emit(new_node)


    # A new tracker was added to our XRServer.
    func _on_tracker_added(tracker_name: StringName, type: int):
        if type == XRServer.TRACKER_ANCHOR:
            var tracker: XRTracker = XRServer.get_tracker(tracker_name)
            if tracker and tracker is OpenXRSpatialEntityTracker:
                _add_tracker(tracker)


    # A tracked managed by XRServer was changed.
    func _on_tracker_updated(_tracker_name: StringName, _type: int):
        # For now we ignore this, there aren't any changes here we need to react
        # to and the instantiated scene can react to this itself if needed.
        pass


    # A tracker was removed from our XRServer.
    func _on_tracker_removed(tracker_name: StringName, type: int):
        if type == XRServer.TRACKER_ANCHOR:
            var tracker: XRTracker = XRServer.get_tracker(tracker_name)
            if _managed_nodes.has(tracker):
                # We emit this right before we remove it!
                removed_spatial_entity.emit(_managed_nodes[tracker])

                # Remove the node.
                remove_child(_managed_nodes[tracker])

                # Queue free the node.
                _managed_nodes[tracker].queue_free()

                # And remove from our managed nodes.
                _managed_nodes.erase(tracker)


ទីតាំងយុថ្កាលំហ (Spatial anchors)
----------------------------------

Spatial anchors អនុញ្ញាតឱ្យយើងផ្គូផ្គងទីតាំងក្នុងពិភពពិតទៅក្នុងពិភពនិម្មិតរបស់យើង តាមរបៀបដែល XR runtime នឹងបន្តតាមដានទីតាំងទាំងនេះ និងកែសម្រួលពួកវាតាមតម្រូវការ។
ប្រសិនបើមានការគាំទ្រ anchors អាចត្រូវបានធ្វើឱ្យមានលក្ខណៈអចិន្ត្រៃយ៍ (persistent) ដែលមានន័យថា anchors នឹងត្រូវបានបង្កើតឡើងវិញនៅទីតាំងត្រឹមត្រូវ នៅពេលកម្មវិធីរបស់អ្នកចាប់ផ្តើមម្តងទៀត។

អ្នកអាចគិតដល់ករណីប្រើប្រាស់ដូចជា៖
- ការដាក់បង្អួចនិម្មិតជុំវិញលំហរបស់អ្នក ដែលត្រូវបានបង្កើតឡើងវិញនៅពេលកម្មវិធីរបស់អ្នកចាប់ផ្តើមឡើងវិញ
- ការដាក់វត្ថុនិម្មិតនៅលើតុ ឬនៅលើជញ្ជាំងរបស់អ្នក ហើយឱ្យពួកវាត្រូវបានបង្កើតឡើងវិញ

Spatial anchors ត្រូវបានតាមដានដោយប្រើវត្ថុ :ref:`OpenXRAnchorTracker<class_OpenXRAnchorTracker>`
ដែលបានចុះឈ្មោះជាមួយ XRServer។

នៅពេលចាំបាច់ ទីតាំងនៃ spatial anchor នឹងត្រូវបានធ្វើបច្ចុប្បន្នភាពដោយស្វ័យប្រវត្តិ; pose នៅលើ tracker ដែលពាក់ព័ន្ធនឹងត្រូវបានធ្វើបច្ចុប្បន្នភាព ហើយដូច្នេះ node :ref:`XRAnchor3D<class_XRAnchor3D>` នឹងផ្លាស់ប្តូរទីតាំង។

នៅពេល spatial anchor មួយត្រូវបានធ្វើឱ្យមានលក្ខណៈអចិន្ត្រៃយ៍ លេខសម្គាល់តែមួយគត់ជាសកល (Universally Unique Identifier ឬ UUID) ត្រូវបានផ្តល់ឱ្យ anchor នោះ។ អ្នកនឹងត្រូវរក្សាទុកលេខនេះរួមជាមួយព័ត៌មានណាមួយដែលអ្នកត្រូវការដើម្បីបង្កើត scene ឡើងវិញ។
នៅក្នុងកូដឧទាហរណ៍ខាងក្រោម យើងគ្រាន់តែហៅ ``set_scene_path`` និង ``get_scene_path`` ប៉ុន្តែអ្នកនឹងត្រូវផ្តល់ការអនុវត្តផ្ទាល់ខ្លួនរបស់អ្នកសម្រាប់អនុគមន៍ទាំងនេះ។

ដើម្បីបង្កើត persistent anchor អ្នកត្រូវអនុវត្តតាមលំដាប់លំដោយជាក់លាក់មួយ៖
- បង្កើត spatial anchor
- រង់ចាំរហូតដល់ស្ថានភាពតាមដានប្តូរទៅជា ``ENTITY_TRACKING_STATE_TRACKING``
- ធ្វើឱ្យ anchor មានលក្ខណៈអចិន្ត្រៃយ៍
- ទទួលយក UUID ហើយរក្សាទុកវា

នៅពេលរកឃើញ persistent anchor ដែលមានស្រាប់ tracker ថ្មីមួយត្រូវបានបន្ថែមដែលមាន UUID កំណត់រួចជាស្រេច។ ភាពខុសគ្នានៅក្នុងលំហូរការងារនេះហើយ ដែលអនុញ្ញាតឱ្យយើងឆ្លើយតបបានត្រឹមត្រូវចំពោះ persistent anchors ថ្មី និងដែលមានស្រាប់។

.. note::

    ប្រសិនបើអ្នកដកភាពអចិន្ត្រៃយ៍ចេញពី anchor (unpersist) នោះ UUID នឹងត្រូវបានបំផ្លាញ ប៉ុន្តែ anchor មិនត្រូវបានដកចេញដោយស្វ័យប្រវត្តិទេ។
    អ្នកនឹងត្រូវឆ្លើយតបទៅនឹងការបញ្ចប់នៃការដកភាពអចិន្ត្រៃយ៍របស់ anchor ហើយបន្ទាប់មកសម្អាតវា។
    ម្យ៉ាងទៀត អ្នកនឹងទទួលបានកំហុស (error) ប្រសិនបើអ្នកព្យាយាមបំផ្លាញ anchor ដែលនៅតែមានលក្ខណៈអចិន្ត្រៃយ៍។

ដើម្បីបំពេញប្រព័ន្ធ anchor របស់យើង យើងចាប់ផ្តើមដោយបង្កើត scene មួយដែលយើងនឹងកំណត់ជា scene សម្រាប់បង្កើត anchors នៅលើ spatial manager node របស់យើង។

scene នេះគួរតែមាន node :ref:`XRAnchor3D<class_XRAnchor3D>` ជា root ប៉ុន្តែមិនមានអ្វីផ្សេងទៀតទេ។ យើងនឹងបន្ថែម script ទៅវា ដែលនឹងផ្ទុក subscene មួយដែលមានផ្នែករូបភាពជាក់ស្តែងនៃ anchor របស់យើង ដើម្បីឱ្យយើងអាចបង្កើត anchors ផ្សេងៗគ្នានៅក្នុង scene របស់យើង។
យើងនឹងសន្មតថាគោលបំណងគឺធ្វើឱ្យ anchors ទាំងនេះមានលក្ខណៈអចិន្ត្រៃយ៍ ហើយរក្សាទុកផ្លូវ (path) ទៅកាន់ subscene នេះជា metadata សម្រាប់ UUID របស់យើង។

.. code-block:: gdscript

    class_name OpenXRSpatialAnchor3D
    extends XRAnchor3D

    var anchor_tracker: OpenXRAnchorTracker
    var child_scene: Node
    var made_persistent: bool = false

    ## Return the scene path for our UUID.
    func get_scene_path(p_uuid: String) -> String:
        # Placeholder, implement this.
        return ""


    ## Store our scene path for our UUID.
    func set_scene_path(p_uuid: String, p_scene_path: String):
        # Placeholder, implement this.
        pass


    ## Remove info related to our UUID.
    func remove_uuid(p_uuid: String):
        # Placeholder, implement this.
        pass


    ## Set our child scene for this anchor, call this when creating a new anchor.
    func set_child_scene(p_child_scene_path: String):
        var packed_scene: PackedScene = load(p_child_scene_path)
        if not packed_scene:
            return

        child_scene = packed_scene.instantiate()
        if not child_scene:
            return

        add_child(child_scene)


    # Called when our tracking state changes.
    func _on_spatial_tracking_state_changed(new_state) -> void:
        if new_state == OpenXRSpatialEntityTracker.ENTITY_TRACKING_STATE_TRACKING and not made_persistent:
            # Only attempt to do this once.
            made_persistent = true

            # This warning is optional if you don't want to rely on persistence.
            if not OpenXRSpatialAnchorCapability.is_spatial_persistence_supported():
                push_warning("Persistent spatial anchors are not supported on this device!")
                return

            # Make this persistent, this will notify that the UUID changed on the anchor,
            # we can then store our scene path which we've already applied to our
            # tracked scene.
            OpenXRSpatialAnchorCapability.persist_anchor(anchor_tracker, RID(), Callable())


    func _on_uuid_changed() -> void:
        if anchor_tracker.uuid != "":
            made_persistent = true

            if child_scene:
                # If we already have a subscene, save that with the UUID.
                set_scene_path(anchor_tracker.uuid, child_scene.scene_file_path)
            else:
                # If we do not, look up the UUID in our stored cache.
                var scene_path: String = get_scene_path(anchor_tracker.uuid)
                if scene_path.is_empty():
                    # Give a warning that we don't have a scene file stored for this UUID.
                    push_warning("Unknown UUID given, can't determine child scene.")

                    # Load a default scene so we can at least see something.
                    set_child_scene("res://unknown_anchor.tscn")
                    return

                set_child_scene(scene_path)


    func _ready():
        anchor_tracker = XRServer.get_tracker(tracker)
        if anchor_tracker:
            _on_uuid_changed()

            anchor_tracker.spatial_tracking_state_changed.connect(_on_spatial_tracking_state_changed)
            anchor_tracker.uuid_changed.connect(_on_uuid_changed)

ដោយមាន anchor scene របស់យើងរួចរាល់ យើងអាចបន្ថែមអនុគមន៍ពីរបីទៅក្នុង script របស់ spatial manager ដើម្បីបង្កើត ឬដកចេញ anchors៖

.. code-block:: gdscript

    ...

    ## Create a new spatial anchor with the associated child scene.
    ## If persistent anchors are supported, this will be created as a persistent node
    ## and we will store the child scene path with the anchor's UUID for future recreation.
    func create_spatial_anchor(p_transform: Transform3D, p_child_scene_path: String):
        # Do we have anchor support?
        if not OpenXRSpatialAnchorCapability.is_spatial_anchor_supported():
            push_error("Spatial anchors are not supported on this device!")
            return

        # Adjust our transform to local space.
        var t: Transform3D = global_transform.inverse() * p_transform

        # Create anchor on our current manager.
        var new_anchor = OpenXRSpatialAnchorCapability.create_new_anchor(t, RID())
        if not new_anchor:
            push_error("Couldn't create an anchor for %s." % [ p_child_scene_path ])
            return

        # Creating a new anchor should have resulted in an XRAnchor being added to the scene
        # by our manager. We can thus continue assuming this has happened.

        var anchor_scene = get_tracked_scene(new_anchor)
        if not anchor_scene:
            push_error("Couldn't locate anchor scene for %s, has the manager been configured with an applicable anchor scene?" % [ new_anchor.name ])
            return
        if not anchor_scene is OpenXRSpatialAnchor3D:
            push_error("Anchor scene for %s is not an OpenXRSpatialAnchor3D scene, has the manager been configured with an applicable anchor scene?" % [ new_anchor.name ])
            return

        anchor_scene.set_child_scene(p_child_scene_path)


    ## Removes this spatial anchor from our scene.
    ## If the spatial anchor is persistent, the associated UUID will be cleared.
    func remove_spatial_anchor(p_anchor: XRAnchor3D):
        # Do we have anchor support?
        if not OpenXRSpatialAnchorCapability.is_spatial_anchor_supported():
            push_error("Spatial anchors are not supported on this device!")
            return

        var tracker: XRTracker = XRServer.get_tracker(p_anchor.tracker)
        if tracker and tracker is OpenXRAnchorTracker:
            var anchor_tracker: OpenXRAnchorTracker = tracker
            if anchor_tracker.has_uuid() and OpenXRSpatialAnchorCapability.is_spatial_persistence_supported():
                # If we have a UUID we should first make the anchor unpersistent
                # and then remove it on its callback.
                remove_uuid(anchor_tracker.uuid)
                OpenXRSpatialAnchorCapability.unpersist_anchor(anchor_tracker, RID(), _on_unpersist_complete)
            else:
                # Otherwise we can just remove it.
                # This will remove it from the XRServer, which in turn will trigger cleaning up our node.
                OpenXRSpatialAnchorCapability.remove_anchor(tracker)


    func _on_unpersist_complete(p_tracker: XRTracker):
        # Our tracker is now no longer persistent, we can remove it.
        OpenXRSpatialAnchorCapability.remove_anchor(p_tracker)


    ## Retrieve the scene we've added for a given tracker (if any).
    func get_tracked_scene(p_tracker: XRTracker) -> XRNode3D:
        for node in get_children():
            if node is XRNode3D and node.tracker == p_tracker.name:
                return node

        return null

.. note::

    ហាក់ដូចជាមានអ្វីអស្ចារ្យបន្តិចកើតឡើងនៅក្នុងកូដខាងលើ។
    រាល់ពេលដែល spatial anchor ត្រូវបានបង្កើត ឬដកចេញនៅលើ anchor capability របស់យើង
    វត្ថុ tracker ដែលពាក់ព័ន្ធត្រូវបានបង្កើត ឬបំផ្លាញ។
    លទ្ធផលនេះធ្វើឱ្យ spatial manager បន្ថែម ឬដកចេញ child scene សម្រាប់ anchor នេះ។
    ដូច្នេះហើយ យើងអាចពឹងផ្អែកលើចំណុចនេះនៅទីនេះ។

ការតាមដានផ្ទៃរាបស្មើ (Plane tracking)
---------------------------------------

Plane tracking អនុញ្ញាតឱ្យយើងចាប់យកផ្ទៃនានា ដូចជាជញ្ជាំង កម្រាលឥដ្ឋ ពិដាន និងតុនៅជុំវិញអ្នកលេង។ ទិន្នន័យនេះអាចមកពីការថតបន្ទប់ (room capture) ដែលធ្វើឡើងដោយអ្នកប្រើប្រាស់នៅពេលណាមួយក្នុងអតីតកាល ឬត្រូវបានចាប់យកផ្ទាល់ដោយឧបករណ៍ចាប់សញ្ញាអុបទិក (optical sensors)។
extension សម្រាប់ plane tracking មិនបែងចែកភាពខុសគ្នានៅត្រង់នេះទេ។

.. note::

    XR runtimes មួយចំនួនតម្រូវឱ្យមាន vendor extensions ដើម្បីបើក និង/ឬកំណត់រចនាសម្ព័ន្ធដំណើរការនេះ
    ប៉ុន្តែទិន្នន័យនឹងត្រូវបានបង្ហាញតាមរយៈ extension នេះ។

កូដដែលយើងបានសរសេរខាងលើសម្រាប់ spatial manager នឹងចាប់យកផ្ទៃរាបស្មើថ្មីរបស់យើងរួចជាស្រេច។
យើងគ្រាន់តែត្រូវរៀបចំ scene ថ្មីមួយ ហើយកំណត់ scene នោះទៅឱ្យ spatial manager។

root node សម្រាប់ scene នេះត្រូវតែជា node :ref:`XRAnchor3D<class_XRAnchor3D>`។
យើងនឹងបន្ថែម node :ref:`StaticBody3D<class_StaticBody3D>` ជា child និងបន្ថែម node
:ref:`CollisionShape3D<class_CollisionShape3D>` និង :ref:`MeshInstance3D<class_MeshInstance3D>`
ជា children នៃ static body។

.. image:: img/openxr_plane_anchor.webp

static body និង collision shape នឹងអនុញ្ញាតឱ្យយើងធ្វើឱ្យផ្ទៃរាបស្មើអាចធ្វើអន្តរកម្មបាន។

mesh instance node អនុញ្ញាតឱ្យយើងប្រើប្រាស់សម្ភារៈ "hole punch" ទៅលើផ្ទៃរាបស្មើ
នៅពេលផ្សំជាមួយ passthrough វាប្រែផ្ទៃរាបស្មើរបស់យើងទៅជាឧបករណ៍បាំងរូបភាព (visual occluder)។
ម្យ៉ាងវិញទៀត យើងអាចកំណត់សម្ភារៈមួយដែលនឹងបង្ហាញផ្ទៃរាបស្មើសម្រាប់ការបំបាត់កំហុស (debugging)។

យើងកំណត់រចនាសម្ព័ន្ធសម្ភារៈនេះជាសម្ភារៈ ``material_override`` នៅលើ MeshInstance3D របស់យើង។
សម្រាប់សម្ភារៈ "hole punch" របស់យើង សូមបង្កើត :ref:`ShaderMaterial<class_ShaderMaterial>`
ហើយប្រើកូដខាងក្រោមជា shader code៖

.. code-block:: glsl

    shader_type spatial;
    render_mode unshaded, shadow_to_opacity;

    void fragment() {
        ALBEDO = vec3(0.0, 0.0, 0.0);
    }

យើងក៏ត្រូវបន្ថែម script ទៅក្នុង scene របស់យើងផងដែរ ដើម្បីធានាថា collision និង mesh របស់យើងត្រូវបានអនុវត្ត។

.. code-block:: gdscript

    extends XRAnchor3D

    var plane_tracker: OpenXRPlaneTracker

    func _update_mesh_and_collision():
        if plane_tracker:
            # Place our static body using our offset so both collision
            # and mesh are positioned correctly.
            $StaticBody3D.transform = plane_tracker.get_mesh_offset()

            # Set our mesh so we can occlude the surface.
            $StaticBody3D/MeshInstance3D.mesh = plane_tracker.get_mesh()

            # And set our shape so we can have things collide things with our surface.
            $StaticBody3D/CollisionShape3D.shape = plane_tracker.get_shape()


    func _ready():
        plane_tracker = XRServer.get_tracker(tracker)
        if plane_tracker:
            _update_mesh_and_collision()

            plane_tracker.mesh_changed.connect(_update_mesh_and_collision)

ប្រសិនបើមានការគាំទ្រដោយ XR runtime មាន metadata បន្ថែមដែលអ្នកអាចសួរ (query) នៅលើវត្ថុ plane tracker។
អ្វីដែលគួរឱ្យកត់សម្គាល់ជាពិសេសគឺលក្ខណៈសម្បត្តិ ``plane_label`` ដែលប្រសិនបើមាន វានឹងកំណត់ប្រភេទនៃផ្ទៃ។
សូមពិនិត្យមើលឯកសារ class :ref:`OpenXRPlaneTracker<class_OpenXRPlaneTracker>` សម្រាប់ព័ត៌មានបន្ថែម។

ការតាមដានសញ្ញាសម្គាល់ (Marker tracking)
----------------------------------------

Marker tracking ចាប់យកសញ្ញាសម្គាល់ជាក់លាក់នៅក្នុងពិភពពិត។ ជាធម្មតាទាំងនេះគឺជារូបភាពបោះពុម្ព ដូចជាកូដ QR ជាដើម។

API បង្ហាញការគាំទ្រសម្រាប់កូដ ៤ ប្រភេទផ្សេងគ្នា គឺកូដ QR, Micro QR, Aruco និង April tags
ទោះជាយ៉ាងណាក៏ដោយ XR runtimes មិនត្រូវបានតម្រូវឱ្យគាំទ្រពួកវាទាំងអស់នោះទេ។

នៅពេលសញ្ញាសម្គាល់ត្រូវបានចាប់បាន វត្ថុ :ref:`OpenXRMarkerTracker<class_OpenXRMarkerTracker>` ត្រូវបានបង្កើត (instantiated) និងចុះឈ្មោះជាមួយ XRServer។

កូដ spatial manager ដែលមានស្រាប់របស់យើងបានចាប់យកពួកវារួចហើយ អ្វីដែលយើងត្រូវធ្វើគឺបង្កើត scene មួយដែលមាន node :ref:`XRAnchor3D<class_XRAnchor3D>` នៅ root រក្សាទុកវា ហើយកំណត់វាទៅឱ្យ spatial manager ជា scene សម្រាប់បង្កើតសម្រាប់សញ្ញាសម្គាល់។

marker tracker គួរតែត្រូវបានកំណត់រចនាសម្ព័ន្ធយ៉ាងពេញលេញនៅពេលត្រូវបានកំណត់ ដូច្នេះអ្វីដែលត្រូវការគឺអនុគមន៍ ``_ready`` ដែលឆ្លើយតបទៅនឹងទិន្នន័យសញ្ញាសម្គាល់។ ខាងក្រោមនេះគឺជាគំរូសម្រាប់កូដដែលត្រូវការ៖

.. code-block:: gdscript

    extends XRAnchor3D

    var marker_tracker: OpenXRMarkerTracker

    func _ready():
        marker_tracker = XRServer.get_tracker(tracker)
        if marker_tracker:
            match marker_tracker.marker_type:
                OpenXRSpatialComponentMarkerList.MARKER_TYPE_QRCODE:
                    var data = marker_tracker.get_marker_data()
                    if data is String:
                        # Data is a QR code as a string, usually a URL.
                        pass
                    elif data is PackedByteArray:
                        # Data is binary, can be anything.
                        pass
                OpenXRSpatialComponentMarkerList.MARKER_TYPE_MICRO_QRCODE:
                    var data = marker_tracker.get_marker_data()
                    if data is String:
                        # Data is a QR code as a string, usually a URL.
                        pass
                    elif data is PackedByteArray:
                        # Data is binary, can be anything.
                        pass
                OpenXRSpatialComponentMarkerList.MARKER_TYPE_ARUCO:
                    # Use marker_tracker.marker_id to identify the marker.
                    pass
                OpenXRSpatialComponentMarkerList.MARKER_TYPE_APRIL_TAG:
                    # Use marker_tracker.marker_id to identify the marker.
                    pass

ដូចដែលយើងអាចឃើញ កូដ QR ផ្តល់នូវប្លុកទិន្នន័យដែលជា string ឬ byte array។
Aruco និង April tags ផ្តល់នូវ ID ដែលត្រូវបានអានចេញពីកូដ។

វាអាស្រ័យលើករណីប្រើប្រាស់របស់អ្នកអំពីវិធីល្អបំផុតក្នុងការភ្ជាប់ទិន្នន័យសញ្ញាសម្គាល់ទៅនឹង scene ដែលត្រូវផ្ទុក។
ឧទាហរណ៍មួយគឺការ encode ឈ្មោះនៃ asset ដែលអ្នកចង់បង្ហាញនៅក្នុងកូដ QR។

ការចូលប្រើ Backend (Backend access)
------------------------------------

សម្រាប់គោលបំណងភាគច្រើន ប្រព័ន្ធស្នូលរួមជាមួយ vendor extensions ណាមួយ គួរតែជាអ្វីដែលអ្នកប្រើប្រាស់ភាគច្រើននឹងប្រើប្រាស់តាមដែលបានផ្តល់ជូន។

សម្រាប់អ្នកដែលកំពុងអនុវត្ត vendor extensions ឬអ្នកដែលតក្កវិជ្ជាភ្ជាប់មកជាមួយស្រាប់មិនទាន់គ្រប់គ្រាន់ ការចូលប្រើ backend ត្រូវបានផ្តល់ជូនតាមរយៈសំណុំនៃវត្ថុ singleton។

វត្ថុទាំងនេះក៏អាចប្រើដើម្បីសួររកសមត្ថភាពណាខ្លះដែលត្រូវបានគាំទ្រដោយឧបករណ៍ពាក់ក្បាល (headset) ដែលកំពុងប្រើប្រាស់ផងដែរ។
យើងបានបន្ថែមកូដដែលពិនិត្យរកចំណុចទាំងនេះរួចហើយនៅក្នុងកូដ spatial manager និង spatial anchor របស់យើងនៅក្នុងផ្នែកខាងលើ។

.. note::

    ប្រព័ន្ធអង្គធាតុលំហនឹងរុំព័ទ្ធអង្គធាតុ OpenXR ជាច្រើននៅក្នុង resources ដែលត្រូវបានត្រឡប់មកវិញជា RIDs។

ស្នូលអង្គធាតុលំហ (Spatial entity core)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

មុខងារស្នូលនៃអង្គធាតុលំហត្រូវបានបង្ហាញតាមរយៈ singleton
:ref:`OpenXRSpatialEntityExtension<class_OpenXRSpatialEntityExtension>`។

តក្កវិជ្ជាជាក់លាក់ត្រូវបានបង្ហាញតាមរយៈសមត្ថភាព (capabilities) ដែលណែនាំប្រភេទសមាសភាគឯកទេស
និងផ្តល់សិទ្ធិចូលប្រើប្រភេទអង្គធាតុជាក់លាក់ ទោះជាយ៉ាងណាក៏ដោយ ពួកវាទាំងអស់ប្រើប្រាស់យន្តការដូចគ្នាសម្រាប់ចូលប្រើទិន្នន័យអង្គធាតុដែលគ្រប់គ្រងដោយប្រព័ន្ធអង្គធាតុលំហ។

យើងនឹងចាប់ផ្តើមដោយពិនិត្យមើលសមាសភាគនីមួយៗដែលបង្កើតជាប្រព័ន្ធស្នូល។

បរិបទលំហ (Spatial contexts)
"""""""""""""""""""""""""""""

spatial context គឺជាវត្ថុចម្បងដែលតាមរយៈវា យើងសួរ (query) ប្រព័ន្ធអង្គធាតុលំហ។
Spatial contexts អនុញ្ញាតឱ្យយើងកំណត់រចនាសម្ព័ន្ធរបៀបដែលយើងធ្វើអន្តរកម្មជាមួយសមត្ថភាពមួយ ឬច្រើន។

វាត្រូវបានណែនាំឱ្យបង្កើត spatial context មួយសម្រាប់សមត្ថភាពនីមួយៗដែលអ្នកចង់ធ្វើអន្តរកម្មជាមួយ តាមពិតទៅ នេះគឺជាអ្វីដែល Godot ធ្វើសម្រាប់តក្កវិជ្ជាភ្ជាប់មកជាមួយស្រាប់របស់វា។

យើងចាប់ផ្តើមដោយកំណត់វត្ថុកំណត់រចនាសម្ព័ន្ធសមត្ថភាព (capability configuration objects) សម្រាប់សមត្ថភាពដែលយើងចង់ចូលប្រើ។
សមត្ថភាពនីមួយៗនឹងបើកសមាសភាគដែលយើងគាំទ្រសម្រាប់សមត្ថភាពនោះ។
ការកំណត់អាចកំណត់ថាសមាសភាគណាខ្លះនឹងត្រូវបានបើក។
យើងនឹងពិនិត្យមើលវត្ថុកំណត់រចនាសម្ព័ន្ធទាំងនេះឱ្យកាន់តែលម្អិត នៅពេលយើងពិនិត្យមើលសមត្ថភាពដែលគាំទ្រនីមួយៗ។

ការបង្កើត spatial context គឺជាសកម្មភាពអសមកាល (asynchronous action)។ នេះមានន័យថាយើងស្នើសុំឱ្យ XR runtime បង្កើត spatial context ហើយនៅចំណុចណាមួយនាពេលអនាគត XR runtime នឹងផ្តល់លទ្ធផលមកឱ្យយើង។

script ខាងក្រោមគឺជាការចាប់ផ្តើមនៃឧទាហរណ៍របស់យើង ហើយអាចត្រូវបានបន្ថែមជា node ទៅក្នុង scene របស់អ្នក។
វាបង្ហាញពីការបង្កើត spatial context សម្រាប់ plane tracking
និងរៀបចំការរកឃើញអង្គធាតុ (entity discovery) របស់យើង។

.. code-block:: gdscript

    extends Node

    var spatial_context: RID

    func _set_up_spatial_context():
        # Already set up?
        if spatial_context:
            return

        # Not supported or we're not yet ready?
        if not OpenXRSpatialPlaneTrackingCapability.is_supported():
            return

        # We'll use plane tracking as an example here, our configuration object
        # here does not have any additional configuration. It just needs to exist.
        var plane_capability : OpenXRSpatialCapabilityConfigurationPlaneTracking = OpenXRSpatialCapabilityConfigurationPlaneTracking.new()

        var future_result : OpenXRFutureResult = OpenXRSpatialEntityExtension.create_spatial_context([ plane_capability ])

        # Wait for async completion.
        await future_result.completed

        # Obtain our result.
        spatial_context = future_result.get_result_value()
        if spatial_context:
            # Connect to our discovery signal.
            OpenXRSpatialEntityExtension.spatial_discovery_recommended.connect(_on_perform_discovery)

            # Perform our initial discovery.
            _on_perform_discovery(spatial_context)


    func _enter_tree():
        var openxr_interface : OpenXRInterface = XRServer.find_interface("OpenXR")
        if openxr_interface and openxr_interface.is_initialized():
            # Just in case our session hasn't started yet,
            # call our spatial context creation on start.
            openxr_interface.session_begun.connect(_set_up_spatial_context)

            # And in case it is already up and running, call it already,
            # it will exit if we've called it too early.
            _set_up_spatial_context()


    func _exit_tree():
        if spatial_context:
            # Disconnect from our discovery signal.
            OpenXRSpatialEntityExtension.spatial_discovery_recommended.disconnect(_on_perform_discovery)

            # Free our spatial context, this will clean it up.
            OpenXRSpatialEntityExtension.free_spatial_context(spatial_context)
            spatial_context = RID()

        var openxr_interface : OpenXRInterface = XRServer.find_interface("OpenXR")
        if openxr_interface and openxr_interface.is_initialized():
            openxr_interface.session_begun.disconnect(_set_up_spatial_context)


    func _on_perform_discovery(p_spatial_context):
        # See next section.
        pass

Discovery snapshots
"""""""""""""""""""

នៅពេល spatial context របស់យើងត្រូវបានបង្កើតឡើង XR runtime នឹងចាប់ផ្តើមគ្រប់គ្រងអង្គធាតុលំហស្របតាមការកំណត់រចនាសម្ព័ន្ធនៃសមត្ថភាពដែលបានបញ្ជាក់។

ដើម្បីស្វែងរកអង្គធាតុថ្មី ឬទទួលបានព័ត៌មានអំពីអង្គធាតុបច្ចុប្បន្នរបស់យើង យើងអាចបង្កើត discovery snapshot មួយ។ នេះនឹងប្រាប់ XR runtime ឱ្យប្រមូលទិន្នន័យជាក់លាក់ដែលទាក់ទងនឹងអង្គធាតុលំហទាំងអស់ដែលកំពុងត្រូវបានគ្រប់គ្រងដោយ spatial context។

អនុគមន៍នេះគឺជាអសមកាល ព្រោះវាអាចចំណាយពេលខ្លះដើម្បីប្រមូលទិន្នន័យនេះ និងផ្តល់លទ្ធផលរបស់វា។
ជាទូទៅ អ្នកនឹងចង់ធ្វើ discovery snapshot នៅពេលរកឃើញអង្គធាតុថ្មី។
OpenXR បញ្ចេញ event មួយនៅពេលមានអង្គធាតុថ្មីដែលត្រូវដំណើរការ លទ្ធផលនេះធ្វើឱ្យ signal ``spatial_discovery_recommended`` ត្រូវបានបញ្ចេញដោយ singleton
:ref:`OpenXRSpatialEntityExtension<class_OpenXRSpatialEntityExtension>` របស់យើង។

កត់សម្គាល់នៅក្នុងកូដឧទាហរណ៍ខាងលើ យើងបានភ្ជាប់ទៅកាន់ signal នេះ និងហៅវិធីសាស្ត្រ ``_on_perform_discovery`` នៅលើ node របស់យើងរួចហើយ។ ចូរយើងអនុវត្តវា៖

.. code-block:: gdscript

    ...

    var discovery_result : OpenXRFutureResult

    func _on_perform_discovery(p_spatial_context):
        # We get this signal for all spatial contexts, so exit if this is not for us.
        if p_spatial_context != spatial_context:
            return

        # If we currently have an ongoing discovery result, cancel it.
        if discovery_result:
            discovery_result.cancel_future()

        # Perform our discovery.
        discovery_result = OpenXRSpatialEntityExtension.discover_spatial_entities(spatial_context, [ \
                OpenXRSpatialEntityExtension.COMPONENT_TYPE_BOUNDED_2D, \
                OpenXRSpatialEntityExtension.COMPONENT_TYPE_PLANE_ALIGNMENT \
            ])

        # Wait for async completion.
        await discovery_result.completed

        var snapshot : RID = discovery_result.get_spatial_snapshot()
        if snapshot:
            # Process our snapshot result.
            _process_snapshot(snapshot)

            # And clean up our snapshot.
            OpenXRSpatialEntityExtension.free_spatial_snapshot(snapshot)

        # clean up our discovery result.
	    discovery_result = null

    func _process_snapshot(p_snapshot):
        # See further down.
        pass


សូមកត់សម្គាល់ថា នៅពេលហៅ ``discover_spatial_entities`` យើងបញ្ជាក់បញ្ជីនៃសមាសភាគ។
សំណួររកឃើញ (discovery query) នឹងស្វែងរកអង្គធាតុណាមួយដែលត្រូវបានគ្រប់គ្រងដោយ spatial context និងមានសមាសភាគយ៉ាងហោចណាស់មួយក្នុងចំណោមសមាសភាគដែលបានបញ្ជាក់។

Update snapshots
""""""""""""""""

ការធ្វើ update snapshot អនុញ្ញាតឱ្យយើងទទួលបានព័ត៌មានថ្មីៗអំពីអង្គធាតុដែលយើងបានរកឃើញរួចហើយពីមុនជាមួយនឹង discovery snapshot របស់យើង។
អនុគមន៍នេះគឺជាសមកាល (synchronous) ហើយមានបំណងចម្បងដើម្បីទទួលបានទិន្នន័យស្ថានភាព និងទីតាំង ហើយអាចដំណើរការនៅរៀងរាល់ frame។

ជាទូទៅ អ្នកនឹងធ្វើ update snapshots តែនៅពេលដែលអង្គធាតុទំនងជាមានការផ្លាស់ប្តូរ ឬមានដំណើរការអាយុកាល (lifetime process) ប៉ុណ្ណោះ។ ឧទាហរណ៍ដ៏ល្អនៃរឿងនេះគឺ persistent anchors និងសញ្ញាសម្គាល់ (markers)។ សូមពិនិត្យមើលឯកសារអំពីសមត្ថភាពណាមួយដើម្បីកំណត់ថាតើរឿងនេះចាំបាច់ឬអត់។

វាមិនចាំបាច់សម្រាប់ plane tracking ទេ ទោះជាយ៉ាងណាក៏ដោយ ដើម្បីបំពេញឧទាហរណ៍របស់យើង ខាងក្រោមនេះគឺជាឧទាហរណ៍នៃរបៀបដែល update snapshot នឹងមើលទៅសម្រាប់ plane tracking ប្រសិនបើយើងត្រូវការវា៖

.. code-block:: gdscript

    ...

    func _process(_delta):
        if not spatial_context:
            return

        if entities.is_empty():
            return

        var entity_rids: Array[RID]
        for entity_id in entities:
            entity_rids.push_back(entities[entity_id].entity)

        var snapshot : RID = OpenXRSpatialEntityExtension.update_spatial_entities(spatial_context, entity_rids, [ \
                OpenXRSpatialEntityExtension.COMPONENT_TYPE_BOUNDED_2D, \
                OpenXRSpatialEntityExtension.COMPONENT_TYPE_PLANE_ALIGNMENT \
            ])
        if snapshot:
            # Process our snapshot.
            _process_snapshot(snapshot)

            # And clean up our snapshot.
            OpenXRSpatialEntityExtension.free_spatial_snapshot(snapshot)

សូមកត់សម្គាល់ថា នៅក្នុងឧទាហរណ៍របស់យើងនៅទីនេះ យើងកំពុងប្រើអនុគមន៍ ``_process_snapshot`` ដូចគ្នាដើម្បីដំណើរការ snapshot។
នេះសមហេតុផលក្នុងស្ថានភាពភាគច្រើន។ ទោះជាយ៉ាងណាក៏ដោយ ប្រសិនបើសមាសភាគដែលអ្នកបានបញ្ជាក់នៅពេលបង្កើត snapshot
មានភាពខុសគ្នារវាង discovery snapshot និង update snapshot របស់អ្នក
អ្នកត្រូវតែគិតគូរពីសមាសភាគផ្សេងគ្នាទាំងនោះ។

ការសួរទិន្នន័យពី snapshots (Querying snapshots)
""""""""""""""""""""""""""""""""""""""""""""""""

នៅពេលយើងមាន snapshot មួយ យើងអាចដំណើរការសំណួរ (queries) លើ snapshot នោះដើម្បីទទួលបានទិន្នន័យដែលផ្ទុកនៅខាងក្នុង។
snapshot ត្រូវបានធានាថានឹងនៅដដែលមិនផ្លាស់ប្តូរ រហូតដល់អ្នក free វា។

សម្រាប់សមាសភាគនីមួយៗដែលយើងបានបន្ថែមទៅក្នុង snapshot របស់យើង យើងមានវត្ថុទិន្នន័យ (data object) ភ្ជាប់មកជាមួយ។
វត្ថុទិន្នន័យនេះមានមុខងារពីរយ៉ាង គឺការបន្ថែមវាទៅក្នុងសំណួររបស់អ្នកធានាថាយើងសួររកប្រភេទសមាសភាគនោះ
ហើយវាគឺជាវត្ថុដែលទិន្នន័យដែលបានសួរត្រូវបានផ្ទុកចូល។

មានវត្ថុទិន្នន័យពិសេសមួយដែលត្រូវតែបន្ថែមទៅក្នុងបញ្ជីសំណើរបស់យើងជានិច្ចជាធាតុដំបូងគេបំផុត នោះគឺ :ref:`OpenXRSpatialQueryResultData<class_OpenXRSpatialQueryResultData>`។
វត្ថុនេះនឹងផ្ទុកធាតុមួយសម្រាប់អង្គធាតុដែលបានត្រឡប់មកវិញនីមួយៗ ជាមួយនឹង ID តែមួយគត់របស់វា និងស្ថានភាពបច្ចុប្បន្ននៃអង្គធាតុនោះ។

ដើម្បីបំពេញតក្កវិជ្ជា discovery របស់យើង យើងបន្ថែមដូចខាងក្រោម៖

.. code-block:: gdscript

    ...

    var entities : Dictionary[int, OpenXRSpatialEntityTracker]

    func _process_snapshot(p_snapshot):
        # Always include our query result data.
        var query_result_data : OpenXRSpatialQueryResultData = OpenXRSpatialQueryResultData.new()

        # Add our bounded 2D component data.
        var bounded2d_list : OpenXRSpatialComponentBounded2DList = OpenXRSpatialComponentBounded2DList.new()

        # And our plane alignment component data.
        var alignment_list : OpenXRSpatialComponentPlaneAlignmentList = OpenXRSpatialComponentPlaneAlignmentList.new()

        if OpenXRSpatialEntityExtension.query_snapshot(p_snapshot, [ query_result_data, bounded2d_list, alignment_list]):
            for i in query_result_data.get_get_capacity():
                var entity_id = query_result_data.get_entity_id(i)
                var entity_state = query_result_data.get_entity_state(i)

                if entity_state == OpenXRSpatialEntityTracker.ENTITY_TRACKING_STATE_STOPPED:
                    # This state should only appear when doing an update snapshot
                    # and tells us this entity is no longer tracked.
                    # We thus remove it from our dictionary which should result
                    # in the entity being cleaned up.
                    if entities.has(entity_id):
                        var entity_tracker : OpenXRSpatialEntityTracker = entities[entity_id]
                        entity_tracker.spatial_tracking_state = entity_state
                        XRServer.remove_tracker(entity_tracker)
                        entities.erase(entity_id)
                else:
                    var entity_tracker : OpenXRSpatialEntityTracker
                    var register_with_xr_server : bool = false
                    if entities.has(entity_id):
                        entity_tracker = entities[entity_id]
                    else:
                        entity_tracker = OpenXRSpatialEntityTracker.new()
                        entity_tracker.entity = OpenXRSpatialEntityExtension.make_spatial_entity(spatial_context, entity_id)
                        entities[entity_id] = entity_tracker
                        register_with_xr_server = true

                    # Copy the state.
                    entity_tracker.spatial_tracking_state = entity_state

                    # If we're tracking, we should query the rest of our components.
                    if entity_state == OpenXRSpatialEntityTracker.ENTITY_TRACKING_STATE_TRACKING:
                        var center_pose : Transform3D = bounded2d_list.get_center_pose(i)
                        entity_tracker.set_pose("default", center_pose, Vector3(), Vector3(), XRPose.XR_TRACKING_CONFIDENCE_HIGH)

                        # For this example I'm using OpenXRSpatialEntityTracker which does not
                        # hold further data. You should extend this class to store the additional
                        # state retrieved. For plane tracking this would be OpenXRPlaneTracker
                        # and we can store the following data in the tracker:
                        var size : Vector2 = bounded2d_list.get_size(i)
                        var alignment = alignment_list.get_plane_alignment(i)
                    else:
                        entity_tracker.invalidate_pose("default")

                    # We don't register our tracker until after we've set our initial data.
                    if register_with_xr_server:
                        XRServer.add_tracker(entity_tracker)

.. note::

    នៅក្នុងឧទាហរណ៍ខាងលើ យើងកំពុងពឹងផ្អែកលើ ``ENTITY_TRACKING_STATE_STOPPED`` ដើម្បីសម្អាត
    អង្គធាតុលំហដែលលែងត្រូវបានតាមដាន។ នេះអាចប្រើបានតែជាមួយ update snapshots ប៉ុណ្ណោះ។

    សម្រាប់សមត្ថភាពដែលពឹងផ្អែកតែលើ discovery snapshots អ្នកអាចធ្វើការសម្អាតដោយផ្អែកលើ
    អង្គធាតុដែលលែងជាផ្នែកនៃ snapshot ជំនួសឱ្យការពឹងផ្អែកលើការផ្លាស់ប្តូរស្ថានភាព។

អង្គធាតុលំហ (Spatial entities)
"""""""""""""""""""""""""""""""

ជាមួយនឹងព័ត៌មានខាងលើ ឥឡូវនេះយើងដឹងពីរបៀបសួរអង្គធាតុលំហរបស់យើង និងទទួលបានព័ត៌មានអំពីពួកវា ប៉ុន្តែមានរឿងបន្តិចបន្តួចទៀតដែលយើងត្រូវពិនិត្យមើលនៅពេលនិយាយអំពីអង្គធាតុខ្លួនឯងផ្ទាល់។

តាមទ្រឹស្តី យើងកំពុងទទួលបានទិន្នន័យទាំងអស់របស់យើងពី snapshots របស់យើង ទោះជាយ៉ាងណាក៏ដោយ OpenXR មាន API បន្ថែមមួយ
ដែលយើងបង្កើតវត្ថុអង្គធាតុលំហពី entity ID របស់យើង។
ខណៈពេលដែលវត្ថុនេះមាន XR runtime ដឹងថាយើងកំពុងប្រើប្រាស់អង្គធាតុនេះ ហើយថា
អង្គធាតុមិនត្រូវបានសម្អាតមុនពេលកំណត់ទេ។ នេះគឺជាលក្ខខណ្ឌតម្រូវជាមុនសម្រាប់ការធ្វើ update query លើអង្គធាតុនេះ។

នៅក្នុងកូដឧទាហរណ៍របស់យើង យើងធ្វើដូច្នេះដោយហៅ ``OpenXRSpatialEntityExtension.make_spatial_entity``។

APIs អង្គធាតុលំហមួយចំនួននឹងបង្កើតវត្ថុឱ្យយើងដោយស្វ័យប្រវត្តិ។
ក្នុងករណីនេះ យើងត្រូវហៅ ``OpenXRSpatialEntityExtension.add_spatial_entity`` ដើម្បីចុះឈ្មោះ
វត្ថុដែលបានបង្កើតជាមួយនឹងការអនុវត្តរបស់យើង។

អនុគមន៍ទាំងពីរត្រឡប់មកវិញនូវ RID មួយដែលយើងអាចប្រើនៅក្នុងអនុគមន៍បន្ថែមទៀតដែលត្រូវការវត្ថុអង្គធាតុរបស់យើង។

នៅពេលយើងរួចរាល់ យើងអាចហៅ ``OpenXRSpatialEntityExtension.free_spatial_entity``។

សូមកត់សម្គាល់ថាយើងមិនបានធ្វើដូច្នេះនៅក្នុងកូដឧទាហរណ៍របស់យើងទេ។ នេះត្រូវបានគ្រប់គ្រងដោយស្វ័យប្រវត្តិនៅពេល instance
:ref:`OpenXRSpatialEntityTracker<class_OpenXRSpatialEntityTracker>` របស់យើងត្រូវបានបំផ្លាញ។

សមត្ថភាព Spatial anchor
~~~~~~~~~~~~~~~~~~~~~~~~~

Spatial anchors ត្រូវបានគ្រប់គ្រងដោយវត្ថុ singleton
:ref:`OpenXRSpatialAnchorCapability<class_OpenXRSpatialAnchorCapability>` របស់យើង។
បន្ទាប់ពីវគ្គ OpenXR ត្រូវបានបង្កើត អ្នកអាចហៅ ``OpenXRSpatialAnchorCapability.is_spatial_anchor_supported``
ដើម្បីពិនិត្យមើលថាតើមុខងារ spatial anchor ត្រូវបានគាំទ្រនៅលើ hardware របស់អ្នកឬអត់។

សមត្ថភាព spatial anchor មានលក្ខណៈខុសប្លែកបន្តិចពីអ្វីដែលយើងបានបង្ហាញខាងលើ។

ប្រព័ន្ធ spatial anchor អនុញ្ញាតឱ្យយើងកំណត់អត្តសញ្ញាណ តាមដាន រក្សាទុកជាអចិន្ត្រៃយ៍ (persist) និងចែករំលែកទីតាំងរូបវន្ត។
អ្វីដែលធ្វើឱ្យវាខុសគ្នាគឺថា យើងកំពុងបង្កើត និងបំផ្លាញ anchor ហើយដូច្នេះគឺកំពុងគ្រប់គ្រងវដ្តជីវិត (lifecycle) របស់វា។

ដូច្នេះយើងប្រើប្រាស់ប្រព័ន្ធ discovery ដើម្បីរកឃើញតែ anchors ដែលបានបង្កើត និងរក្សាទុកជាអចិន្ត្រៃយ៍នៅក្នុងវគ្គមុនៗ
ឬ anchors ដែលបានចែករំលែកជាមួយយើងប៉ុណ្ណោះ។

.. note::

    ការចែករំលែក anchors បច្ចុប្បន្នមិនត្រូវបានគាំទ្រនៅក្នុងលក្ខណៈបច្ចេកទេស spatial entities ទេ។

ដូចដែលយើងបានបង្ហាញនៅក្នុងឧទាហរណ៍របស់យើងពីមុន យើងតែងតែចាប់ផ្តើមជាមួយនឹងការបង្កើត spatial context ប៉ុន្តែឥឡូវនេះដោយប្រើវត្ថុកំណត់រចនាសម្ព័ន្ធ
:ref:`OpenXRSpatialCapabilityConfigurationAnchor<class_OpenXRSpatialCapabilityConfigurationAnchor>`។
យើងនឹងបង្ហាញឧទាហរណ៍នៃកូដនេះ បន្ទាប់ពីយើងពិភាក្សាអំពី persistence scopes។
ជាដំបូង យើងនឹងពិនិត្យមើលការគ្រប់គ្រង local anchors។

មិនមានភាពខុសគ្នាក្នុងការបង្កើត spatial anchors ពីអ្វីដែលយើងបានពិភាក្សាជុំវិញតក្កវិជ្ជាភ្ជាប់មកជាមួយស្រាប់នោះទេ។ រឿងសំខាន់តែមួយគត់គឺការបញ្ជូន spatial context ផ្ទាល់ខ្លួនរបស់អ្នកជាប៉ារ៉ាម៉ែត្រទៅឱ្យ
``OpenXRSpatialAnchorCapability.create_new_anchor``។

ការធ្វើឱ្យ anchor មានលក្ខណៈអចិន្ត្រៃយ៍តម្រូវឱ្យអ្នករង់ចាំរហូតដល់ anchor កំពុងតាមដាន នេះមានន័យថាអ្នកត្រូវតែធ្វើ update queries សម្រាប់ anchor ណាមួយដែលអ្នកបង្កើត ដើម្បីឱ្យអ្នកអាចដំណើរការការផ្លាស់ប្តូរស្ថានភាព។

ដើម្បីបើកការធ្វើឱ្យ anchors មានលក្ខណៈអចិន្ត្រៃយ៍ អ្នកក៏ត្រូវរៀបចំ persistence scope ផងដែរ។
នៅក្នុងផ្នែកស្នូលនៃ OpenXR មាន persistence scopes ពីរប្រភេទត្រូវបានគាំទ្រ៖

.. list-table:: Persistence scopes
   :header-rows: 1

   * - Enum
     - ការពិពណ៌នា
   * - PERSISTENCE_SCOPE_SYSTEM_MANAGED
     - ផ្តល់ឱ្យកម្មវិធីនូវសិទ្ធិអានតែប៉ុណ្ណោះ (ពោលគឺកម្មវិធីមិនអាចកែប្រែកន្លែងផ្ទុកនេះបានទេ)
       ទៅកាន់អង្គធាតុលំហដែលត្រូវបានរក្សាទុកជាអចិន្ត្រៃយ៍ និងគ្រប់គ្រងដោយប្រព័ន្ធ។
       កម្មវិធីអាចប្រើ UUID នៅក្នុងសមាសភាគ persistence សម្រាប់កន្លែងផ្ទុកនេះ ដើម្បីភ្ជាប់ទំនាក់ទំនងអង្គធាតុឆ្លងកាត់ spatial contexts និងការចាប់ផ្តើមឧបករណ៍ឡើងវិញ។
   * - PERSISTENCE_SCOPE_LOCAL_ANCHORS
     - ប្រតិបត្តិការ persistence និងការចូលប្រើទិន្នន័យត្រូវបានកំណត់ត្រឹម spatial anchors នៅលើឧបករណ៍តែមួយ
       សម្រាប់អ្នកប្រើប្រាស់ និងកម្មវិធីដូចគ្នា (ដោយប្រើអនុគមន៍ :ref:`persist_anchor() <class_openxrspatialanchorcapability_method_persist_anchor>` និង
       :ref:`unpersist_anchor() <class_openxrspatialanchorcapability_method_persist_anchor>`)

យើងនឹងចាប់ផ្តើមជាមួយនឹង script ថ្មីមួយដែលគ្រប់គ្រង spatial anchors របស់យើង។ វានឹងស្រដៀងទៅនឹង script ដែលបានបង្ហាញពីមុន ប៉ុន្តែមានភាពខុសគ្នាបន្តិចបន្តួច។

ចំណុចដំបូងគឺការបង្កើត persistence scope របស់យើង។

.. code-block:: gdscript

    extends Node

    var persistence_context : RID

    func _set_up_persistence_context():
        # Already set up?
        if persistence_context:
            # Check our spatial context.
            _set_up_spatial_context()
            return

        # Not supported or we're not yet ready? Just exit.
        if not OpenXRSpatialAnchorCapability.is_spatial_anchor_supported():
            return

        # If we can't use a persistence scope, just create our spatial context without one.
        if not OpenXRSpatialAnchorCapability.is_spatial_persistence_supported():
            _set_up_spatial_context()
            return

        var scope : int = 0
        if OpenXRSpatialAnchorCapability.is_persistence_scope_supported(OpenXRSpatialAnchorCapability.PERSISTENCE_SCOPE_LOCAL_ANCHORS):
            scope = OpenXRSpatialAnchorCapability.PERSISTENCE_SCOPE_LOCAL_ANCHORS
        elif OpenXRSpatialAnchorCapability.is_persistence_scope_supported(OpenXRSpatialAnchorCapability.PERSISTENCE_SCOPE_SYSTEM_MANAGED):
            scope = OpenXRSpatialAnchorCapability.PERSISTENCE_SCOPE_SYSTEM_MANAGED
        else:
            # Don't have a known persistence scope, report and just set up without it.
            push_error("No known persistence scope is supported.")
            _set_up_spatial_context()
            return

        # Create our persistence scope.
        var future_result : OpenXRFutureResult = OpenXRSpatialAnchorCapability.create_persistence_context(scope)
        if not future:
            # Couldn't create persistence scope? Just set up without it.
            _set_up_spatial_context()
            return

        # Now wait for our process to complete.
        await future_result.completed

        # Get our result.
        persistence_context = future_result.get_result()
        if persistence_context:
            # Now set up our spatial context.
            _set_up_spatial_context()


    func _enter_tree():
        var openxr_interface : OpenXRInterface = XRServer.find_interface("OpenXR")
        if openxr_interface and openxr_interface.is_initialized():
            # Just in case our session hasn't started yet,
            # call our context creation on start beginning with our persistence scope.
            openxr_interface.session_begun.connect(_set_up_persistence_context)

            # And in case it is already up and running, call it already,
            # it will exit if we've called it too early.
            _set_up_persistence_context()


    func _exit_tree():
        if spatial_context:
            # Disconnect from our discovery signal.
            OpenXRSpatialEntityExtension.spatial_discovery_recommended.disconnect(_on_perform_discovery)

            # Free our spatial context, this will clean it up.
            OpenXRSpatialEntityExtension.free_spatial_context(spatial_context)
            spatial_context = RID()

        if persistence_context:
            # Free our persistence context...
            OpenXRSpatialAnchorCapability.free_persistence_context(persistence_context)
            persistence_context = RID()

        var openxr_interface : OpenXRInterface = XRServer.find_interface("OpenXR")
        if openxr_interface and openxr_interface.is_initialized():
            openxr_interface.session_begun.disconnect(_set_up_persistence_context)

ដោយមាន persistence scope របស់យើងត្រូវបានបង្កើតឡើង ឥឡូវនេះយើងអាចបង្កើត spatial context របស់យើងបានហើយ។

.. code-block:: gdscript

    ...

    var spatial_context: RID

    func _set_up_spatial_context():
        # Already set up?
        if spatial_context:
            return

        # Not supported or we're not yet set up.
        if not OpenXRSpatialAnchorCapability.is_spatial_anchor_supported():
            return

        # Create our anchor capability.
        var anchor_capability : OpenXRSpatialCapabilityConfigurationAnchor = OpenXRSpatialCapabilityConfigurationAnchor.new()

        # And set up our persistence configuration object (if needed).
        var persistence_config : OpenXRSpatialContextPersistenceConfig
        if persistence_context:
            persistence_config = OpenXRSpatialContextPersistenceConfig.new()
            persistence_config.add_persistence_context(persistence_context)

        var future_result : OpenXRFutureResultg = OpenXRSpatialEntityExtension.create_spatial_context([ anchor_capability ], persistence_config)

        # Wait for async completion.
        await future_result.completed

        # Obtain our result.
        spatial_context = future_result.get_result_value()
        if spatial_context:
            # Connect to our discovery signal.
            OpenXRSpatialEntityExtension.spatial_discovery_recommended.connect(_on_perform_discovery)

            # Perform our initial discovery.
            _on_perform_discovery(spatial_context)


ការបង្កើត discovery snapshot សម្រាប់ anchors របស់យើងគឺស្ទើរតែដូចគ្នាទៅនឹងអ្វីដែលយើងបានធ្វើពីមុន ទោះជាយ៉ាងណាក៏ដោយ វាសមហេតុផលក្នុងការបង្កើត snapshot របស់យើងសម្រាប់តែ persistent anchors ប៉ុណ្ណោះ។ យើងស្គាល់ anchors ដែលយើងបានបង្កើតក្នុងអំឡុងពេលវគ្គរបស់យើងរួចហើយ យើងគ្រាន់តែចង់ចូលប្រើ anchors ដែលមកពី XR runtime ប៉ុណ្ណោះ។

យើងក៏ចង់ធ្វើ update queries ជាប្រចាំផងដែរ នៅទីនេះយើងចាប់អារម្មណ៍តែលើស្ថានភាពប៉ុណ្ណោះ ដូច្នេះយើងចង់ដំណើរការ snapshot របស់យើងខុសគ្នាបន្តិច។

ប្រព័ន្ធ anchor ផ្តល់ឱ្យយើងនូវសិទ្ធិចូលប្រើសមាសភាគពីរ៖

.. list-table:: សមាសភាគ Anchor
   :header-rows: 1

   * - សមាសភាគ
     - Data class
     - ការពិពណ៌នា
   * - COMPONENT_TYPE_ANCHOR
     - :ref:`OpenXRSpatialComponentAnchorList<class_OpenXRSpatialComponentAnchorList>`
     - ផ្តល់ឱ្យយើងនូវ pose (ទីតាំង + ទិសដៅ) នៃ anchor នីមួយៗ
   * - COMPONENT_TYPE_PERSISTENCE
     - :ref:`OpenXRSpatialComponentPersistenceList<class_OpenXRSpatialComponentPersistenceList>`
     - ផ្តល់ឱ្យយើងនូវស្ថានភាព persistence និង UUID នៃ anchor នីមួយៗ

.. code-block:: gdscript

    ...

    var discovery_result : OpenXRFutureResult
    var entities : Dictionary[int, OpenXRAnchorTracker]

    func _on_perform_discovery(p_spatial_context):
        # We get this signal for all spatial contexts, so exit if this is not for us.
        if p_spatial_context != spatial_context:
            return

        # Skip this if we don't have a persistence context.
        if not persistence_context:
            return

        # If we currently have an ongoing discovery result, cancel it.
        if discovery_result:
            discovery_result.cancel_future()

        # Perform our discovery.
        discovery_result = OpenXRSpatialEntityExtension.discover_spatial_entities(spatial_context, [ \
                OpenXRSpatialEntityExtension.COMPONENT_TYPE_ANCHOR, \
                OpenXRSpatialEntityExtension.COMPONENT_TYPE_PERSISTENCE \
            ])

        # Wait for async completion.
        await discovery_result.completed

        var snapshot : RID = discovery_result.get_spatial_snapshot()
        if snapshot:
            # Process our snapshot result.
            _process_snapshot(snapshot, true)

            # And clean up our snapshot.
            OpenXRSpatialEntityExtension.free_spatial_snapshot(snapshot)

        # clean up our discovery result.
	    discovery_result = null


    func _process(_delta):
        if not spatial_context:
            return

        if entities.is_empty():
            return

        var entity_rids: Array[RID]
        for entity_id in entities:
            entity_rids.push_back(entities[entity_id].entity)

        # We just want our anchor component here.
        var snapshot : RID = OpenXRSpatialEntityExtension.update_spatial_entities(spatial_context, entity_rids, [ \
                OpenXRSpatialEntityExtension.COMPONENT_TYPE_ANCHOR, \
            ])
        if snapshot:
            # Process our snapshot.
            _process_snapshot(snapshot)

            # And clean up our snapshot.
            OpenXRSpatialEntityExtension.free_spatial_snapshot(snapshot)


    func _process_snapshot(p_snapshot, p_get_uuids):
        pass


ជាចុងក្រោយ យើងអាចដំណើរការ snapshot របស់យើង។ សូមកត់សម្គាល់ថាយើងកំពុងប្រើ :ref:`OpenXRAnchorTracker<class_OpenXRAnchorTracker>`
ជា tracker class របស់យើង ព្រោះវាមានការគាំទ្រទាំងអស់សម្រាប់ anchors ភ្ជាប់មកជាមួយស្រាប់រួចហើយ។

.. code-block:: gdscript

    ...

    func _process_snapshot(p_snapshot, p_get_uuids):
        var result_data : Array

        # Always include our query result data.
        var query_result_data : OpenXRSpatialQueryResultData = OpenXRSpatialQueryResultData.new()
        result_data.push_back(query_result_data)

        # Add our anchor component data.
        var anchor_list : OpenXRSpatialComponentAnchorList = OpenXRSpatialComponentAnchorList.new()
        result_data.push_back(anchor_list)

        # And our persistent component data.
        var persistent_list : OpenXRSpatialComponentPersistenceList
        if p_get_uuids:
            # Only add this when we need it.
            persistent_list = OpenXRSpatialComponentPersistenceList.new()
            result_data.push_back(persistent_list)

        if OpenXRSpatialEntityExtension.query_snapshot(p_snapshot, result_data):
            for i in query_result_data.get_get_capacity():
                var entity_id = query_result_data.get_entity_id(i)
                var entity_state = query_result_data.get_entity_state(i)

                if entity_state == OpenXRSpatialEntityTracker.ENTITY_TRACKING_STATE_STOPPED:
                    # This state should only appear when doing an update snapshot
                    # and tells us this entity is no longer tracked.
                    # We thus remove it from our dictionary which should result
                    # in the entity being cleaned up.
                    if entities.has(entity_id):
                        var entity_tracker : OpenXRAnchorTracker = entities[entity_id]
                        entity_tracker.spatial_tracking_state = entity_state
                        XRServer.remove_tracker(entity_tracker)
                        entities.erase(entity_id)
                else:
                    var entity_tracker : OpenXRAnchorTracker
                    var register_with_xr_server : bool = false
                    if entities.has(entity_id):
                        entity_tracker = entities[entity_id]
                    else:
                        entity_tracker = OpenXRAnchorTracker.new()
                        entity_tracker.entity = OpenXRSpatialEntityExtension.make_spatial_entity(spatial_context, entity_id)
                        entities[entity_id] = entity_tracker
                        register_with_xr_server = true

                    # Copy the state.
                    entity_tracker.spatial_tracking_state = entity_state

                    # If we're tracking, we update our position.
                    if entity_state == OpenXRSpatialEntityTracker.ENTITY_TRACKING_STATE_TRACKING:
                        var anchor_transform = anchor_list.get_entity_pose(i)
                        entity_tracker.set_pose("default", anchor_transform, Vector3(), Vector3(), XRPose.XR_TRACKING_CONFIDENCE_HIGH)
                    else:
                        entity_tracker.invalidate_pose("default")

                    # But persistence data is a big exception, it can be provided even if we're not tracking.
                    if p_get_uuids:
                        var persistent_state = persistent_list.get_persistent_state(i)
                        if persistent_state == 1:
                            entity_tracker.uuid = persistent_list.get_persistent_uuid(i)

                    # We don't register our tracker until after we've set our initial data.
                    if register_with_xr_server:
                        XRServer.add_tracker(entity_tracker)

សមត្ថភាព Plane tracking
~~~~~~~~~~~~~~~~~~~~~~~~~

Plane tracking ត្រូវបានគ្រប់គ្រងដោយ singleton class
:ref:`OpenXRSpatialPlaneTrackingCapability<class_OpenXRSpatialPlaneTrackingCapability>`។

បន្ទាប់ពីវគ្គ OpenXR ត្រូវបានបង្កើត អ្នកអាចហៅ ``OpenXRSpatialPlaneTrackingCapability.is_supported``
ដើម្បីពិនិត្យមើលថាតើមុខងារ plane tracking ត្រូវបានគាំទ្រនៅលើ hardware របស់អ្នកឬអត់។

ខណៈពេលដែលយើងបានផ្តល់កូដភាគច្រើនសម្រាប់ plane tracking ខាងលើរួចហើយ យើងនឹងបង្ហាញការអនុវត្តពេញលេញខាងក្រោម
ព្រោះវាមានការកែសម្រួលតូចៗមួយចំនួន។
មិនចាំបាច់ធ្វើ update snapshots នៅទីនេះទេ យើងគ្រាន់តែធ្វើ discovery snapshot របស់យើង និងអនុវត្តអនុគមន៍ដំណើរការរបស់យើង។

Plane tracking ផ្តល់សិទ្ធិចូលប្រើសមាសភាគពីរដែលត្រូវបានធានាថាគាំទ្រ និងសមាសភាគស្រេចចិត្តចំនួនបី។

.. list-table:: សមាសភាគ Plane tracking
   :header-rows: 1

   * - សមាសភាគ
     - Data class
     - ការពិពណ៌នា
   * - COMPONENT_TYPE_BOUNDED_2D
     - :ref:`OpenXRSpatialComponentBounded2DList<class_OpenXRSpatialComponentBounded2DList>`
     - ផ្តល់ឱ្យយើងនូវ center pose និងចតុកោណកែងព័ទ្ធជុំវិញ (bounding rectangle) សម្រាប់ផ្ទៃរាបស្មើនីមួយៗ។
   * - COMPONENT_TYPE_PLANE_ALIGNMENT
     - :ref:`OpenXRSpatialComponentPlaneAlignmentList<class_OpenXRSpatialComponentPlaneAlignmentList>`
     - ផ្តល់ឱ្យយើងនូវការតម្រឹម (alignment) នៃផ្ទៃរាបស្មើនីមួយៗ
   * - COMPONENT_TYPE_MESH_2D
     - :ref:`OpenXRSpatialComponentMesh2DList<class_OpenXRSpatialComponentMesh2DList>`
     - ផ្តល់ឱ្យយើងនូវ 2D mesh ដែលបង្កើតរូបរាងផ្ទៃរាបស្មើនីមួយៗ
   * - COMPONENT_TYPE_POLYGON_2D
     - :ref:`OpenXRSpatialComponentPolygon2DList<class_OpenXRSpatialComponentPolygon2DList>`
     - ផ្តល់ឱ្យយើងនូវ 2D polygon ដែលបង្កើតរូបរាងផ្ទៃរាបស្មើនីមួយៗ
   * - COMPONENT_TYPE_PLANE_SEMANTIC_LABEL
     - :ref:`OpenXRSpatialComponentPlaneSemanticLabelList<class_OpenXRSpatialComponentPlaneSemanticLabelList>`
     - ផ្តល់ឱ្យយើងនូវការកំណត់អត្តសញ្ញាណប្រភេទនៃផ្ទៃរាបស្មើនីមួយៗ

វត្ថុកំណត់រចនាសម្ព័ន្ធ plane tracking របស់យើងបានបើកសមាសភាគដែលគាំទ្រទាំងអស់រួចហើយ ប៉ុន្តែយើងនឹងត្រូវសាកសួរវា
ដូច្នេះយើងនឹងរក្សាទុក instance របស់យើងនៅក្នុង member variable មួយ។
យើងអាចប្រើវត្ថុ tracker :ref:`OpenXRPlaneTracker<class_OpenXRPlaneTracker>` របស់យើងដើម្បីរក្សាទុកទិន្នន័យសមាសភាគរបស់យើង។

.. code-block:: gdscript

    extends Node

    var plane_capability : OpenXRSpatialCapabilityConfigurationPlaneTracking
    var spatial_context: RID
    var discovery_result : OpenXRFutureResult
    var entities : Dictionary[int, OpenXRPlaneTracker]

    func _set_up_spatial_context():
        # Already set up?
        if spatial_context:
            return

        # Not supported or we're not yet ready?
        if not OpenXRSpatialPlaneTrackingCapability.is_supported():
            return

        # We'll use plane tracking as an example here, our configuration object
        # here does not have any additional configuration. It just needs to exist.
        plane_capability = OpenXRSpatialCapabilityConfigurationPlaneTracking.new()

        var future_result : OpenXRFutureResult = OpenXRSpatialEntityExtension.create_spatial_context([ plane_capability ])

        # Wait for async completion.
        await future_result.completed

        # Obtain our result.
        spatial_context = future_result.get_result_value()
        if spatial_context:
            # Connect to our discovery signal.
            OpenXRSpatialEntityExtension.spatial_discovery_recommended.connect(_on_perform_discovery)

            # Perform our initial discovery.
            _on_perform_discovery(spatial_context)


    func _enter_tree():
        var openxr_interface : OpenXRInterface = XRServer.find_interface("OpenXR")
        if openxr_interface and openxr_interface.is_initialized():
            # Just in case our session hasn't started yet,
            # call our spatial context creation on start.
            openxr_interface.session_begun.connect(_set_up_spatial_context)

            # And in case it is already up and running, call it already,
            # it will exit if we've called it too early.
            _set_up_spatial_context()


    func _exit_tree():
        if spatial_context:
            # Disconnect from our discovery signal.
            OpenXRSpatialEntityExtension.spatial_discovery_recommended.disconnect(_on_perform_discovery)

            # Free our spatial context, this will clean it up.
            OpenXRSpatialEntityExtension.free_spatial_context(spatial_context)
            spatial_context = RID()

        var openxr_interface : OpenXRInterface = XRServer.find_interface("OpenXR")
        if openxr_interface and openxr_interface.is_initialized():
            openxr_interface.session_begun.disconnect(_set_up_spatial_context)


    func _on_perform_discovery(p_spatial_context):
        # We get this signal for all spatial contexts, so exit if this is not for us.
        if p_spatial_context != spatial_context:
            return

        # If we currently have an ongoing discovery result, cancel it.
        if discovery_result:
            discovery_result.cancel_future()

        # Perform our discovery.
        discovery_result = OpenXRSpatialEntityExtension.discover_spatial_entities(spatial_context, \
                plane_capability.get_enabled_components())

        # Wait for async completion.
        await discovery_result.completed

        var snapshot : RID = discovery_result.get_spatial_snapshot()
        if snapshot:
            # Process our snapshot result.
            _process_snapshot(snapshot)

            # And clean up our snapshot.
            OpenXRSpatialEntityExtension.free_spatial_snapshot(snapshot)

        # clean up our discovery result.
	    discovery_result = null

    func _process_snapshot(p_snapshot):
        var result_data : Array

        # Make a copy of the entities we've currently found.
        var org_entities : PackedInt64Array
        for entity_id in entities:
            org_entities.push_back(entity_id)

        # Always include our query result data.
        var query_result_data : OpenXRSpatialQueryResultData = OpenXRSpatialQueryResultData.new()
        result_data.push_back(query_result_data)

        # Add our bounded 2D component data.
        var bounded2d_list : OpenXRSpatialComponentBounded2DList = OpenXRSpatialComponentBounded2DList.new()
        result_data.push_back(bounded2d_list)

        # And our plane alignment component data.
        var alignment_list : OpenXRSpatialComponentPlaneAlignmentList = OpenXRSpatialComponentPlaneAlignmentList.new()
        result_data.push_back(alignment_list)

        # We need either a Mesh2D or a Polygon2D, we don't need both.
        var mesh2d_list : OpenXRSpatialComponentMesh2DList
        var polygon2d_list : OpenXRSpatialComponentPolygon2DList
        if plane_capability.get_supports_mesh_2d():
            mesh2d_list = OpenXRSpatialComponentMesh2DList.new()
            result_data.push_back(mesh2d_list)
        elif plane_capability.get_supports_polygons():
            polygon2d_list = OpenXRSpatialComponentPolygon2DList.new()
            result_data.push_back(polygon2d_list)

        # And add our semantic labels if supported.
        var label_list : OpenXRSpatialComponentPlaneSemanticLabelList
        if plane_capability.get_supports_labels():
            label_list = OpenXRSpatialComponentPlaneSemanticLabelList.new()
            result_data.push_back(label_list)

        if OpenXRSpatialEntityExtension.query_snapshot(p_snapshot, result_data):
            for i in query_result_data.get_get_capacity():
                var entity_id = query_result_data.get_entity_id(i)
                var entity_state = query_result_data.get_entity_state(i)

                # Remove the entity from our original list.
                if org_entities.has(entity_id):
                    org_entities.erase(entity_id)

                if entity_state == OpenXRSpatialEntityTracker.ENTITY_TRACKING_STATE_STOPPED:
                    # We're not doing update snapshots so we shouldn't get this,
                    # but just to future proof:
                    if entities.has(entity_id):
                        var entity_tracker : OpenXRPlaneTracker = entities[entity_id]
                        entity_tracker.spatial_tracking_state = entity_state
                        XRServer.remove_tracker(entity_tracker)
                        entities.erase(entity_id)
                else:
                    var entity_tracker : OpenXRPlaneTracker
                    var register_with_xr_server : bool = false
                    if entities.has(entity_id):
                        entity_tracker = entities[entity_id]
                    else:
                        entity_tracker = OpenXRPlaneTracker.new()
                        entity_tracker.entity = OpenXRSpatialEntityExtension.make_spatial_entity(spatial_context, entity_id)
                        entities[entity_id] = entity_tracker
                        register_with_xr_server = true

                    # Copy the state.
                    entity_tracker.spatial_tracking_state = entity_state

                    # If we're tracking, we should query the rest of our components.
                    if entity_state == OpenXRSpatialEntityTracker.ENTITY_TRACKING_STATE_TRACKING:
                        var center_pose : Transform3D = bounded2d_list.get_center_pose(i)
                        entity_tracker.set_pose("default", center_pose, Vector3(), Vector3(), XRPose.XR_TRACKING_CONFIDENCE_HIGH)

                        entity_tracker.bounds_size = bounded2d_list.get_size(i)
                        entity_tracker.plane_alignment = alignment_list.get_plane_alignment(i)

                        if mesh2d_list:
                            entity_tracker.set_mesh_data( \
                                    mesh2d_list.get_transform(i), \
                                    mesh2d_list.get_vertices(p_snapshot, i), \
                                    mesh2d_list.get_indices(p_snapshot, i))
                        elif polygon2d_list:
                            # The logic in our tracker will convert the polygon to a mesh.
                            entity_tracker.set_mesh_data( \
                                    polygon2d_list.get_transform(i), \
                                    polygon2d_list.get_vertices(p_snapshot, i))
                        else:
                            entity_tracker.clear_mesh_data()

                        if label_list:
                            entity_tracker.plane_label = label_list.get_plane_semantic_label(i)
                    else:
                        entity_tracker.invalidate_pose("default")

                    # We don't register our tracker until after we've set our initial data.
                    if register_with_xr_server:
                        XRServer.add_tracker(entity_tracker)

        # Any entities we've got left over, we can remove.
        for entity_id in org_entities:
            var entity_tracker : OpenXRPlaneTracker = entities[entity_id]
            entity_tracker.spatial_tracking_state = OpenXRSpatialEntityTracker.ENTITY_TRACKING_STATE_STOPPED
            XRServer.remove_tracker(entity_tracker)
            entities.erase(entity_id)


សមត្ថភាព Marker tracking
~~~~~~~~~~~~~~~~~~~~~~~~~~

Marker tracking ត្រូវបានគ្រប់គ្រងដោយ singleton class
:ref:`OpenXRSpatialMarkerTrackingCapability<class_OpenXRSpatialMarkerTrackingCapability>`។

Marker tracking ដំណើរការស្រដៀងគ្នាទៅនឹង plane tracking ទោះជាយ៉ាងណាក៏ដោយ ឥឡូវនេះយើងកំពុងតាមដានអង្គធាតុជាក់លាក់នៅក្នុងពិភពពិត ដោយផ្អែកលើកូដមួយចំនួនដែលបានបោះពុម្ពនៅលើវត្ថុ ដូចជាក្រដាសមួយសន្លឹកជាដើម។

មានជម្រើស marker tracking ផ្សេងៗគ្នាជាច្រើន។ OpenXR គាំទ្រ ៤ ប្រភេទស្រាប់ តារាងខាងក្រោមផ្តល់ព័ត៌មានបន្ថែម និងឈ្មោះអនុគមន៍សម្រាប់ពិនិត្យមើលថាតើឧបករណ៍ពាក់ក្បាលរបស់អ្នកគាំទ្រជម្រើសណាមួយឬអត់៖

.. list-table:: ជម្រើស Marker tracking
   :header-rows: 1

   * - ជម្រើស
     - ពិនិត្យមើលការគាំទ្រ
     - វត្ថុកំណត់រចនាសម្ព័ន្ធ
   * - April tag
     - ``is_april_tag_supported``
     - :ref:`OpenXRSpatialCapabilityConfigurationAprilTag<class_OpenXRSpatialCapabilityConfigurationAprilTag>`
   * - Aruco
     - ``is_aruco_supported``
     - :ref:`OpenXRSpatialCapabilityConfigurationAruco<class_OpenXRSpatialCapabilityConfigurationAruco>`
   * - QR code
     - ``is_qrcode_supported``
     - :ref:`OpenXRSpatialCapabilityConfigurationQrCode<class_OpenXRSpatialCapabilityConfigurationQrCode>`
   * - Micro QR code
     - ``is_micro_qrcode_supported``
     - :ref:`OpenXRSpatialCapabilityConfigurationMicroQrCode<class_OpenXRSpatialCapabilityConfigurationMicroQrCode>`

ជម្រើសនីមួយៗមានវត្ថុកំណត់រចនាសម្ព័ន្ធផ្ទាល់ខ្លួនរបស់វា ដែលអ្នកអាចប្រើនៅពេលបង្កើតអង្គធាតុលំហ។

កូដ QR អនុញ្ញាតឱ្យអ្នក encode string មួយដែលត្រូវបាន decode ដោយ XR runtime និងអាចចូលប្រើបាននៅពេលរកឃើញសញ្ញាសម្គាល់។
ជាមួយនឹង April tags និង Aruco markers ទិន្នន័យ binary ត្រូវបាន encode ដែលអ្នកអាចចូលប្រើបាននៅពេលរកឃើញសញ្ញាសម្គាល់
ទោះជាយ៉ាងណាក៏ដោយ អ្នកត្រូវកំណត់រចនាសម្ព័ន្ធការចាប់សញ្ញាជាមួយនឹងទម្រង់ decoding ត្រឹមត្រូវ។

ជាឧទាហរណ៍ យើងនឹងបង្កើត spatial context មួយដែលនឹងស្វែងរកកូដ QR និង Aruco markers។

.. code-block:: gdscript

    extends Node

    var qrcode_config : OpenXRSpatialCapabilityConfigurationQrCode
    var aruco_config : OpenXRSpatialCapabilityConfigurationAruco
    var spatial_context: RID

    func _set_up_spatial_context():
        # Already set up?
        if spatial_context:
            return

        var configurations : Array

        # Add our QR code configuration.
        if OpenXRSpatialMarkerTrackingCapability.is_qrcode_supported():
            qrcode_config = OpenXRSpatialCapabilityConfigurationQrCode.new()
            configurations.push_back(qrcode_config)

        # Add our Aruco marker configuration.
        if not OpenXRSpatialMarkerTrackingCapability.is_aruco_supported():
            aruco_config = OpenXRSpatialCapabilityConfigurationAruco.new()
            aruco_config.aruco_dict = OpenXRSpatialCapabilityConfigurationAruco.ARUCO_DICT_7X7_1000
            configurations.push_back(aruco_config)

        # Nothing supported?
        if configurations.is_empty():
            return

        var future_result : OpenXRFutureResult = OpenXRSpatialEntityExtension.create_spatial_context(configurations)

        # Wait for async completion.
        await future_result.completed

        # Obtain our result.
        spatial_context = future_result.get_result_value()
        if spatial_context:
            # Connect to our discovery signal.
            OpenXRSpatialEntityExtension.spatial_discovery_recommended.connect(_on_perform_discovery)

            # Perform our initial discovery.
            _on_perform_discovery(spatial_context)


    func _enter_tree():
        var openxr_interface : OpenXRInterface = XRServer.find_interface("OpenXR")
        if openxr_interface and openxr_interface.is_initialized():
            # Just in case our session hasn't started yet,
            # call our spatial context creation on start.
            openxr_interface.session_begun.connect(_set_up_spatial_context)

            # And in case it is already up and running, call it already,
            # it will exit if we've called it too early.
            _set_up_spatial_context()


    func _exit_tree():
        if spatial_context:
            # Disconnect from our discovery signal.
            OpenXRSpatialEntityExtension.spatial_discovery_recommended.disconnect(_on_perform_discovery)

            # Free our spatial context, this will clean it up.
            OpenXRSpatialEntityExtension.free_spatial_context(spatial_context)
            spatial_context = RID()

        var openxr_interface : OpenXRInterface = XRServer.find_interface("OpenXR")
        if openxr_interface and openxr_interface.is_initialized():
            openxr_interface.session_begun.disconnect(_set_up_spatial_context)


សញ្ញាសម្គាល់នីមួយៗដោយមិនគិតពីប្រភេទ នឹងមានសមាសភាគពីរ៖

.. list-table:: សមាសភាគ Marker tracking
   :header-rows: 1

   * - សមាសភាគ
     - Data class
     - ការពិពណ៌នា
   * - COMPONENT_TYPE_MARKER
     - :ref:`OpenXRSpatialComponentMarkerList<class_OpenXRSpatialComponentMarkerList>`
     - ផ្តល់ឱ្យយើងនូវប្រភេទ, ID (Aruco និង April Tag) និង/ឬ ទិន្នន័យ (QR Code) សម្រាប់សញ្ញាសម្គាល់នីមួយៗ។
   * - COMPONENT_TYPE_BOUNDED_2D
     - :ref:`OpenXRSpatialComponentBounded2DList<class_OpenXRSpatialComponentBounded2DList>`
     - ផ្តល់ឱ្យយើងនូវ center pose និងចតុកោណកែងព័ទ្ធជុំវិញ (bounding rectangle) សម្រាប់ផ្ទៃរាបស្មើនីមួយៗ។

យើងបន្ថែមការអនុវត្ត discovery របស់យើង៖

.. code-block:: gdscript

    ...

    var discovery_result : OpenXRFutureResult
    var entities : Dictionary[int, OpenXRMarkerTracker]

    func _on_perform_discovery(p_spatial_context):
        # We get this signal for all spatial contexts, so exit if this is not for us.
        if p_spatial_context != spatial_context:
            return

        # If we currently have an ongoing discovery result, cancel it.
        if discovery_result:
            discovery_result.cancel_future()

        # Perform our discovery.
        discovery_result = OpenXRSpatialEntityExtension.discover_spatial_entities(spatial_context, [\
                OpenXRSpatialEntityExtension.COMPONENT_TYPE_MARKER, \
                OpenXRSpatialEntityExtension.COMPONENT_TYPE_BOUNDED_2D \
            ])

        # Wait for async completion.
        await discovery_result.completed

        var snapshot : RID = discovery_result.get_spatial_snapshot()
        if snapshot:
            # Process our snapshot result.
            _process_snapshot(snapshot, true)

            # And clean up our snapshot.
            OpenXRSpatialEntityExtension.free_spatial_snapshot(snapshot)

        # clean up our discovery result.
	    discovery_result = null

    func _process_snapshot(p_snapshot, bool p_is_discovery):
        var result_data : Array

        # Make a copy of the entities we've currently found.
        var org_entities : PackedInt64Array
        if p_is_discovery:
            # Only on discovery will we check if we have untracked entities to clean up.
            for entity_id in entities:
                org_entities.push_back(entity_id)

        # Always include our query result data.
        var query_result_data : OpenXRSpatialQueryResultData = OpenXRSpatialQueryResultData.new()
        result_data.push_back(query_result_data)

        # And our marker component data.
        var marker_list : OpenXRSpatialComponentMarkerList
        if p_is_discovery:
            # Only on discovery do we check our marker data
            marker_list = OpenXRSpatialComponentMarkerList.new()
            result_data.push_back(marker_list)

        # Add our bounded 2D component data.
        var bounded2d_list : OpenXRSpatialComponentBounded2DList = OpenXRSpatialComponentBounded2DList.new()
        result_data.push_back(bounded2d_list)

        if OpenXRSpatialEntityExtension.query_snapshot(p_snapshot, result_data):
            for i in query_result_data.get_get_capacity():
                var entity_id = query_result_data.get_entity_id(i)
                var entity_state = query_result_data.get_entity_state(i)

                # Remove the entity from our original list.
                if org_entities.has(entity_id):
                    org_entities.erase(entity_id)

                if entity_state == OpenXRSpatialEntityTracker.ENTITY_TRACKING_STATE_STOPPED:
                    # We should only get this when doing an update,
                    # and we'll remove our marker in that case.
                    if entities.has(entity_id):
                        var entity_tracker : OpenXRMarkerTracker = entities[entity_id]
                        entity_tracker.spatial_tracking_state = entity_state
                        XRServer.remove_tracker(entity_tracker)
                        entities.erase(entity_id)
                else:
                    var entity_tracker : OpenXRMarkerTracker
                    var register_with_xr_server : bool = false
                    if entities.has(entity_id):
                        entity_tracker = entities[entity_id]
                    else:
                        entity_tracker = OpenXRMarkerTracker.new()
                        entity_tracker.entity = OpenXRSpatialEntityExtension.make_spatial_entity(spatial_context, entity_id)
                        entities[entity_id] = entity_tracker
                        register_with_xr_server = true

                    # Copy the state.
                    entity_tracker.spatial_tracking_state = entity_state

                    # If we're tracking, we should query the rest of our components.
                    if entity_state == OpenXRSpatialEntityTracker.ENTITY_TRACKING_STATE_TRACKING:
                        var center_pose : Transform3D = bounded2d_list.get_center_pose(i)
                        entity_tracker.set_pose("default", center_pose, Vector3(), Vector3(), XRPose.XR_TRACKING_CONFIDENCE_HIGH)

                        entity_tracker.bounds_size = bounded2d_list.get_size(i)

                        if p_is_discovery:
                            entity_tracker.marker_type = marker_list.get_marker_type(i)
                            entity_tracker.marker_id = marker_list.get_marker_id(i)
                            entity_tracker.marker_data = marker_list.get_marker_data(p_snapshot, i)
                    else:
                        entity_tracker.invalidate_pose("default")

                    # We don't register our tracker until after we've set our initial data.
                    if register_with_xr_server:
                        XRServer.add_tracker(entity_tracker)

        if p_is_discovery:
            # Any entities we've got left over, we can remove.
            for entity_id in org_entities:
                var entity_tracker : OpenXRMarkerTracker = entities[entity_id]
                entity_tracker.spatial_tracking_state = OpenXRSpatialEntityTracker.ENTITY_TRACKING_STATE_STOPPED
                XRServer.remove_tracker(entity_tracker)
                entities.erase(entity_id)

ហើយយើងបន្ថែមមុខងារ update របស់យើង៖

.. code-block:: gdscript

    ...


    func _process(_delta):
        if not spatial_context:
            return

        if entities.is_empty():
            return

        var entity_rids: Array[RID]
        for entity_id in entities:
            entity_rids.push_back(entities[entity_id].entity)

        # We just want our anchor component here.
        var snapshot : RID = OpenXRSpatialEntityExtension.update_spatial_entities(spatial_context, entity_rids, [ \
                OpenXRSpatialEntityExtension.COMPONENT_TYPE_BOUNDED_2D, \
            ])
        if snapshot:
            # Process our snapshot.
            _process_snapshot(snapshot, false)

            # And clean up our snapshot.
            OpenXRSpatialEntityExtension.free_spatial_snapshot(snapshot)
