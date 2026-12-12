.. _doc_using_multiple_threads:

ការប្រើប្រាស់ threads ច្រើន
============================

.. seealso::

    សម្រាប់បញ្ជីនៃ multithreading primitives នៅក្នុង C++ សូមមើល :ref:`doc_core_concurrency_types`។

Threads
-------

Threads អនុញ្ញាតឱ្យមានការអនុវត្តកូដក្នុងពេលដំណាលគ្នា។ វាអនុញ្ញាតឱ្យផ្ទេរការងារ
ចេញពី main thread។

Godot គាំទ្រ threads និងផ្តល់នូវអនុគមន៍ងាយស្រួលជាច្រើនដើម្បីប្រើប្រាស់ពួកវា។

.. note:: ប្រសិនបើប្រើភាសាផ្សេងទៀត (C#, C++) វាអាចងាយស្រួលជាងក្នុងការប្រើប្រាស់
          threading classes ដែលពួកវាគាំទ្រ។

.. warning::

    មុនពេលប្រើប្រាស់ built-in class នៅក្នុង thread សូមអាន :ref:`doc_thread_safe_apis`
    ជាមុនសិន ដើម្បីពិនិត្យមើលថាតើវាអាចប្រើបានដោយសុវត្ថិភាពនៅក្នុង thread ឬអត់។

ការបង្កើត Thread
----------------

ដើម្បីបង្កើត thread សូមប្រើកូដខាងក្រោម៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var thread: Thread

    # The thread will start here.
    func _ready():
        thread = Thread.new()
        # You can bind multiple arguments to a function Callable.
        thread.start(_thread_function.bind("Wafflecopter"))


    # Run here and exit.
    # The argument is the bound data passed from start().
    func _thread_function(userdata):
        # Print the userdata ("Wafflecopter")
        print("I'm a thread! Userdata is: ", userdata)


    # Thread must be disposed (or "joined"), for portability.
    func _exit_tree():
        thread.wait_to_finish()

 .. code-tab:: cpp C++ .H File

    #pragma once

    #include <godot_cpp/classes/node.hpp>
    #include <godot_cpp/classes/thread.hpp>

    namespace godot {
        class MultithreadingDemo : public Node {
            GDCLASS(MultithreadingDemo, Node);

        private:
            Ref<Thread> worker;

        protected:
            static void _bind_methods();
            void _notification(int p_what);

        public:
            MultithreadingDemo();
            ~MultithreadingDemo();

            void demo_threaded_function();
        };
    } // namespace godot

 .. code-tab:: cpp C++ .CPP File

    #include "multithreading_demo.h"

    #include <godot_cpp/classes/engine.hpp>
    #include <godot_cpp/classes/os.hpp>
    #include <godot_cpp/classes/time.hpp>
    #include <godot_cpp/core/class_db.hpp>
    #include <godot_cpp/variant/utility_functions.hpp>

    using namespace godot;

    void MultithreadingDemo::_bind_methods() {
        ClassDB::bind_method(D_METHOD("threaded_function"), &MultithreadingDemo::demo_threaded_function);
    }

    void MultithreadingDemo::_notification(int p_what) {
        // Prevents this from running in the editor, only during game mode. In Godot 4.3+ use Runtime classes.
        if (Engine::get_singleton()->is_editor_hint()) {
            return;
        }

        switch (p_what) {
            case NOTIFICATION_READY: {
                worker.instantiate();
                worker->start(callable_mp(this, &MultithreadingDemo::demo_threaded_function), Thread::PRIORITY_NORMAL);
            } break;
            case NOTIFICATION_EXIT_TREE: { // Thread must be disposed (or "joined"), for portability.
                // Wait until it exits.
                if (worker.is_valid()) {
                    worker->wait_to_finish();
                }

                worker.unref();
            } break;
        }
    }

    MultithreadingDemo::MultithreadingDemo() {
        // Initialize any variables here.
    }

    MultithreadingDemo::~MultithreadingDemo() {
        // Add your cleanup here.
    }

    void MultithreadingDemo::demo_threaded_function() {
        UtilityFunctions::print("demo_threaded_function started!");
        int i = 0;
        uint64_t start = Time::get_singleton()->get_ticks_msec();
        while (Time::get_singleton()->get_ticks_msec() - start < 5000) {
            OS::get_singleton()->delay_msec(10);
            i++;
        }

        UtilityFunctions::print("demo_threaded_function counted to: ", i, ".");
    }

បន្ទាប់មក អនុគមន៍របស់អ្នកនឹងដំណើរការនៅក្នុង thread ដាច់ដោយឡែករហូតដល់វាត្រឡប់មកវិញ។
ទោះបីជាអនុគមន៍បានត្រឡប់មកវិញរួចហើយក៏ដោយ thread ត្រូវតែប្រមូលយកវា ដូច្នេះសូមហៅ
:ref:`Thread.wait_to_finish()<class_Thread_method_wait_to_finish>` ដែលនឹង
រង់ចាំរហូតដល់ thread រួចរាល់ (ប្រសិនបើមិនទាន់រួចរាល់) បន្ទាប់មកបញ្ចប់វាឱ្យបានត្រឹមត្រូវ។

.. warning::

    ការបង្កើត threads គឺជាប្រតិបត្តិការយឺត ជាពិសេសនៅលើ Windows។ ដើម្បីជៀសវាង
    ការចំណាយប្រសិទ្ធភាពដែលមិនចាំបាច់ សូមប្រាកដថាត្រូវបង្កើត threads មុនពេល
    ដំណើរការធ្ងន់ធ្ងរត្រូវបានត្រូវការ ជំនួសឱ្យការបង្កើត threads ភ្លាមៗនៅពេលត្រូវការ។

    ឧទាហរណ៍ ប្រសិនបើអ្នកត្រូវការ threads ច្រើនក្នុងអំឡុងពេលលេងហ្គេម អ្នកអាចបង្កើត
    threads ខណៈពេលកម្រិតហ្គេមកំពុងផ្ទុក ហើយទើបចាប់ផ្តើមដំណើរការជាមួយ
    ពួកវានៅពេលក្រោយ។

    លើសពីនេះ ការចាក់សោ (locking) និងការដោះសោ (unlocking) mutexes ក៏អាចជាប្រតិបត្តិការដែលចំណាយខ្ពស់ផងដែរ។
    ការចាក់សោគួរតែត្រូវបានធ្វើដោយប្រុងប្រយ័ត្ន; ជៀសវាងការចាក់សោញឹកញាប់ពេក (ឬចាក់សោ
    យូរពេក)។

.. _doc_using_multiple_threads_mutexes:

Mutexes
-------

ការចូលប្រើវត្ថុ ឬទិន្នន័យពី threads ច្រើនមិនតែងតែត្រូវបានគាំទ្រនោះទេ (ប្រសិនបើអ្នក
ធ្វើវា វានឹងបណ្តាលឱ្យមានឥរិយាបថមិនរំពឹងទុក ឬគាំងកម្មវិធី)។ សូមអានឯកសារ
:ref:`doc_thread_safe_apis` ដើម្បីយល់ថា engine APIs ណាខ្លះ
គាំទ្រការចូលប្រើពី thread ច្រើន។

នៅពេលដំណើរការទិន្នន័យផ្ទាល់ខ្លួនរបស់អ្នក ឬហៅអនុគមន៍ផ្ទាល់ខ្លួនរបស់អ្នក ជាគោលការណ៍ សូមព្យាយាម
ជៀសវាងការចូលប្រើទិន្នន័យដូចគ្នាដោយផ្ទាល់ពី threads ខុសៗគ្នា។ អ្នកអាចជួបប្រទះ
បញ្ហាធ្វើសមកាលកម្ម ព្រោះទិន្នន័យមិនតែងតែត្រូវបានធ្វើបច្ចុប្បន្នភាពរវាង CPU cores
នៅពេលត្រូវបានកែប្រែនោះទេ។ ប្រើ :ref:`Mutex<class_Mutex>` ជានិច្ច នៅពេលចូលប្រើ
បំណែកទិន្នន័យមួយពី threads ខុសៗគ្នា។

នៅពេលហៅ :ref:`Mutex.lock()<class_Mutex_method_lock>` thread មួយធានាថា
threads ផ្សេងទៀតទាំងអស់នឹងត្រូវបានរារាំង (ដាក់ក្នុងស្ថានភាពផ្អាក) ប្រសិនបើពួកវាព្យាយាម *lock*
mutex ដូចគ្នា។ នៅពេល mutex ត្រូវបានដោះសោដោយហៅ
:ref:`Mutex.unlock()<class_Mutex_method_unlock>` threads ផ្សេងទៀតនឹងត្រូវបាន
អនុញ្ញាតឱ្យបន្តជាមួយ lock នោះ (ប៉ុន្តែម្តងមួយៗប៉ុណ្ណោះ)។

នេះគឺជាឧទាហរណ៍នៃការប្រើប្រាស់ Mutex៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var counter := 0
    var mutex: Mutex
    var thread: Thread


    # The thread will start here.
    func _ready():
        mutex = Mutex.new()
        thread = Thread.new()
        thread.start(_thread_function)

        # Increase value, protect it with Mutex.
        mutex.lock()
        counter += 1
        mutex.unlock()


    # Increment the value from the thread, too.
    func _thread_function():
        mutex.lock()
        counter += 1
        mutex.unlock()


    # Thread must be disposed (or "joined"), for portability.
    func _exit_tree():
        thread.wait_to_finish()
        print("Counter is: ", counter) # Should be 2.

 .. code-tab:: cpp C++ .H File

    #pragma once

    #include <godot_cpp/templates/mutex.hpp>
    #include <godot_cpp/classes/node.hpp>
    #include <godot_cpp/classes/thread.hpp>

    namespace godot {
        class MutexDemo : public Node {
            GDCLASS(MutexDemo, Node);

        private:
            int counter = 0;
            Ref<Mutex> mutex;
            Ref<Thread> thread;

        protected:
            static void _bind_methods();
            void _notification(int p_what);

        public:
            MutexDemo();
            ~MutexDemo();

            void thread_function();
        };
    } // namespace godot

 .. code-tab:: cpp C++ .CPP File

    #include "mutex_demo.h"

    #include <godot_cpp/classes/engine.hpp>
    #include <godot_cpp/classes/time.hpp>
    #include <godot_cpp/core/class_db.hpp>
    #include <godot_cpp/variant/utility_functions.hpp>

    using namespace godot;

    void MutexDemo::_bind_methods() {
        ClassDB::bind_method(D_METHOD("thread_function"), &MutexDemo::thread_function);
    }

    void MutexDemo::_notification(int p_what) {
        // Prevents this from running in the editor, only during game mode.
        if (Engine::get_singleton()->is_editor_hint()) {
            return;
        }

        switch (p_what) {
            case NOTIFICATION_READY: {
                UtilityFunctions::print("Mutex Demo Counter is starting at: ", counter);
                mutex.instantiate();
                thread.instantiate();
                thread->start(callable_mp(this, &MutexDemo::thread_function), Thread::PRIORITY_NORMAL);

                // Increase value, protect it with Mutex.
                mutex->lock();
                counter += 1;
                UtilityFunctions::print("Mutex Demo Counter is ", counter, " after adding with Mutex protection.");
                mutex->unlock();
            } break;
            case NOTIFICATION_EXIT_TREE: { // Thread must be disposed (or "joined"), for portability.
                // Wait until it exits.
                if (thread.is_valid()) {
                    thread->wait_to_finish();
                }
                thread.unref();

                UtilityFunctions::print("Mutex Demo Counter is ", counter, " at EXIT_TREE."); // Should be 2.
            } break;
        }
    }

    MutexDemo::MutexDemo() {
        // Initialize any variables here.
    }

    MutexDemo::~MutexDemo() {
        // Add your cleanup here.
    }

    // Increment the value from the thread, too.
    void MutexDemo::thread_function() {
        mutex->lock();
        counter += 1;
        mutex->unlock();
    }

Semaphores
----------

ពេលខ្លះអ្នកចង់ឱ្យ thread របស់អ្នកធ្វើការ *"តាមតម្រូវការ"* (*"on demand"*)។ និយាយម្យ៉ាងទៀត ប្រាប់វា
ថាពេលណាត្រូវធ្វើការ ហើយឱ្យវាផ្អាកនៅពេលដែលវាមិនកំពុងធ្វើអ្វីសោះ។
សម្រាប់ការនេះ :ref:`Semaphores<class_Semaphore>` ត្រូវបានប្រើប្រាស់។ អនុគមន៍
:ref:`Semaphore.wait()<class_Semaphore_method_wait>` ត្រូវបានប្រើនៅក្នុង thread ដើម្បី
ផ្អាកវារហូតដល់ទិន្នន័យខ្លះមកដល់។

ជំនួសមកវិញ main thread ប្រើ
:ref:`Semaphore.post()<class_Semaphore_method_post>` ដើម្បីផ្តល់សញ្ញាថាទិន្នន័យ
រួចរាល់សម្រាប់ដំណើរការហើយ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var counter := 0
    var mutex: Mutex
    var semaphore: Semaphore
    var thread: Thread
    var exit_thread := false


    # The thread will start here.
    func _ready():
        mutex = Mutex.new()
        semaphore = Semaphore.new()
        exit_thread = false

        thread = Thread.new()
        thread.start(_thread_function)


    func _thread_function():
        while true:
            semaphore.wait() # Wait until posted.

            mutex.lock()
            var should_exit = exit_thread # Protect with Mutex.
            mutex.unlock()

            if should_exit:
                break

            mutex.lock()
            counter += 1 # Increment counter, protect with Mutex.
            mutex.unlock()


    func increment_counter():
        semaphore.post() # Make the thread process.


    func get_counter():
        mutex.lock()
        # Copy counter, protect with Mutex.
        var counter_value = counter
        mutex.unlock()
        return counter_value


    # Thread must be disposed (or "joined"), for portability.
    func _exit_tree():
        # Set exit condition to true.
        mutex.lock()
        exit_thread = true # Protect with Mutex.
        mutex.unlock()

        # Unblock by posting.
        semaphore.post()

        # Wait until it exits.
        thread.wait_to_finish()

        # Print the counter.
        print("Counter is: ", counter)

 .. code-tab:: cpp C++ .H File

    #pragma once

    #include <godot_cpp/templates/mutex.hpp>
    #include <godot_cpp/classes/node.hpp>
    #include <godot_cpp/classes/semaphore.hpp>
    #include <godot_cpp/classes/thread.hpp>

    namespace godot {
        class SemaphoreDemo : public Node {
            GDCLASS(SemaphoreDemo, Node);

        private:
            int counter = 0;
            Ref<Mutex> mutex;
            Ref<Semaphore> semaphore;
            Ref<Thread> thread;
            bool exit_thread = false;

        protected:
            static void _bind_methods();
            void _notification(int p_what);

        public:
            SemaphoreDemo();
            ~SemaphoreDemo();

            void thread_function();
            void increment_counter();
            int get_counter();
        };
    } // namespace godot

 .. code-tab:: cpp C++ .CPP File

    #include "semaphore_demo.h"

    #include <godot_cpp/classes/engine.hpp>
    #include <godot_cpp/classes/time.hpp>
    #include <godot_cpp/core/class_db.hpp>
    #include <godot_cpp/variant/utility_functions.hpp>

    using namespace godot;

    void SemaphoreDemo::_bind_methods() {
        ClassDB::bind_method(D_METHOD("thread_function"), &SemaphoreDemo::thread_function);
    }

    void SemaphoreDemo::_notification(int p_what) {
        // Prevents this from running in the editor, only during game mode.
        if (Engine::get_singleton()->is_editor_hint()) {
            return;
        }

        switch (p_what) {
            case NOTIFICATION_READY: {
                UtilityFunctions::print("Semaphore Demo Counter is starting at: ", counter);
                mutex.instantiate();
                semaphore.instantiate();
                exit_thread = false;

                thread.instantiate();
                thread->start(callable_mp(this, &SemaphoreDemo::thread_function), Thread::PRIORITY_NORMAL);

                increment_counter(); // Call increment counter to test.
            } break;
            case NOTIFICATION_EXIT_TREE: { // Thread must be disposed (or "joined"), for portability.
                // Set exit condition to true.
                mutex->lock();
                exit_thread = true; // Protect with Mutex.
                mutex->unlock();

                // Unblock by posting.
                semaphore->post();

                // Wait until it exits.
                if (thread.is_valid()) {
                    thread->wait_to_finish();
                }
                thread.unref();

                // Print the counter.
                UtilityFunctions::print("Semaphore Demo Counter is ", get_counter(),  " at EXIT_TREE.");
            } break;
        }
    }

    SemaphoreDemo::SemaphoreDemo() {
        // Initialize any variables here.
    }

    SemaphoreDemo::~SemaphoreDemo() {
        // Add your cleanup here.
    }

    // Increment the value from the thread, too.
    void SemaphoreDemo::thread_function() {
        while (true) {
            semaphore->wait(); // Wait until posted.

            mutex->lock();
            bool should_exit = exit_thread; // Protect with Mutex.
            mutex->unlock();

            if (should_exit) {
                break;
            }

            mutex->lock();
            counter += 1; // Increment counter, protect with Mutex.
            mutex->unlock();
        }
    }

    void SemaphoreDemo::increment_counter() {
        semaphore->post(); // Make the thread process.
    }

    int SemaphoreDemo::get_counter() {
        mutex->lock();
        // Copy counter, protect with Mutex.
        int counter_value = counter;
        mutex->unlock();
        return counter_value;
    }
