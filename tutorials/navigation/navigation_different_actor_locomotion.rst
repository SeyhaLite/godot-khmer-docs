.. _doc_navigation_different_actor_locomotion:

គាំទ្រចលនាផ្សេងៗគ្នារបស់តួអង្គ
==============================

.. image:: img/nav_actor_locomotion.png

ដើម្បីគាំទ្រចលនាផ្សេងៗគ្នារបស់តួអង្គ ដូចជាការអង្គុយចុះ និងការវារ ការរៀបចំផែនទីស្រដៀងគ្នាទៅនឹងការគាំទ្រ :ref:`doc_navigation_different_actor_types` គឺចាំបាច់។

បង្កើត (bake) navigation mesh ផ្សេងៗគ្នាដែលមានកម្ពស់សមស្របសម្រាប់តួអង្គដែលអង្គុយចុះ
ឬវារ ដើម្បីឱ្យពួកគេអាចរកផ្លូវឆ្លងកាត់ផ្នែកចង្អៀតទាំងនោះនៅក្នុងពិភពហ្គេមរបស់អ្នក។

នៅពេលតួអង្គផ្លាស់ប្តូរស្ថានភាពចលនា ឧទាហរណ៍ ក្រោកឈរ ចាប់ផ្តើម
អង្គុយចុះ ឬវារ សូមសួររកផ្លូវពីផែនទីដែលសមស្រប។

ប្រសិនបើឥរិយាបថគេចវេះ (avoidance behavior) ក៏គួរតែផ្លាស់ប្តូរតាមចលនាផងដែរ ឧទាហរណ៍ គេចវេះតែពេលក្រោកឈរ ឬគេចវេះតែ
ភ្នាក់ងារផ្សេងទៀតដែលនៅក្នុងស្ថានភាពចលនាដូចគ្នា សូមប្តូរភ្នាក់ងារគេចវេះរបស់តួអង្គទៅកាន់ផែនទីគេចវេះផ្សេងទៀតរាល់ពេលដែលមានការផ្លាស់ប្តូរចលនា។

.. tabs::
 .. code-tab:: gdscript GDScript

    func update_path():

        if actor_standing:
            path = NavigationServer3D.map_get_path(standing_navigation_map_rid, start_position, target_position, true)
        elif actor_crouching:
            path = NavigationServer3D.map_get_path(crouched_navigation_map_rid, start_position, target_position, true)
        elif actor_crawling:
            path = NavigationServer3D.map_get_path(crawling_navigation_map_rid, start_position, target_position, true)

    func change_agent_avoidance_state():

        if actor_standing:
            NavigationServer3D.agent_set_map(avoidance_agent_rid, standing_navigation_map_rid)
        elif actor_crouching:
            NavigationServer3D.agent_set_map(avoidance_agent_rid, crouched_navigation_map_rid)
        elif actor_crawling:
            NavigationServer3D.agent_set_map(avoidance_agent_rid, crawling_navigation_map_rid)

 .. code-tab:: csharp

    private void UpdatePath()
    {
        if (_actorStanding)
        {
            _path = NavigationServer3D.MapGetPath(_standingNavigationMapRid, _startPosition, _targetPosition, true);
        }
        else if (_actorCrouching)
        {
            _path = NavigationServer3D.MapGetPath(_crouchedNavigationMapRid, _startPosition, _targetPosition, true);
        }
        else if (_actorCrawling)
        {
            _path = NavigationServer3D.MapGetPath(_crawlingNavigationMapRid, _startPosition, _targetPosition, true);
        }
    }

    private void ChangeAgentAvoidanceState()
    {
        if (_actorStanding)
        {
            NavigationServer3D.AgentSetMap(_avoidanceAgentRid, _standingNavigationMapRid);
        }
        else if (_actorCrouching)
        {
            NavigationServer3D.AgentSetMap(_avoidanceAgentRid, _crouchedNavigationMapRid);
        }
        else if (_actorCrawling)
        {
            NavigationServer3D.AgentSetMap(_avoidanceAgentRid, _crawlingNavigationMapRid);
        }
    }

.. note::

    ខណៈពេលដែលសំណួររកផ្លូវអាចត្រូវបានអនុវត្តភ្លាមៗសម្រាប់ផែនទីច្រើន ការប្តូរផែនទីរបស់ភ្នាក់ងារគេចវេះនឹងមានប្រសិទ្ធភាពតែបន្ទាប់ពីការធ្វើសមកាលកម្មម៉ាស៊ីនមេ (server synchronization) បន្ទាប់ប៉ុណ្ណោះ។
