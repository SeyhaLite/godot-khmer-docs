.. _doc_evaluating_expressions:

ការវាយតម្លៃកន្សោម (Evaluating expressions)
==========================================

Godot ផ្តល់នូវថ្នាក់ :ref:`class_Expression` ដែលអ្នកអាចប្រើដើម្បីវាយតម្លៃកន្សោម (expressions)។

កន្សោមអាចជា៖

- កន្សោមគណិតវិទ្យា ដូចជា ``(2 + 4) * 16/4.0``។
- កន្សោមប៊ូលីន (boolean) ដូចជា ``true && false``។
- ការហៅវិធីសាស្ត្រភ្ជាប់មកជាមួយ ដូចជា ``deg_to_rad(90)``។
- ការហៅវិធីសាស្ត្រនៅលើស្គ្រីបដែលផ្តល់ដោយអ្នកប្រើប្រាស់ ដូចជា ``update_health()``
  ប្រសិនបើ ``base_instance`` ត្រូវបានកំណត់ទៅតម្លៃផ្សេងពី ``null`` នៅពេលហៅ
  :ref:`Expression.execute() <class_Expression_method_execute>`។

.. note::

    ថ្នាក់ Expression គឺឯករាជ្យពី GDScript។
    វាអាចប្រើបានបើទោះបីជាអ្នក compile Godot ដោយបិទម៉ូឌុល GDScript ក៏ដោយ។

ការប្រើប្រាស់មូលដ្ឋាន
---------------------

ដើម្បីវាយតម្លៃកន្សោមគណិតវិទ្យា សូមប្រើ៖

::

    var expression = Expression.new()
    expression.parse("20 + 10*2 - 5/2.0")
    var result = expression.execute()
    print(result)  # 37.5

ប្រមាណវិធីខាងក្រោមអាចប្រើបាន៖

+-----------------------+--------------------------------------------------------------------------------------+
| ប្រមាណវិធី (Operator) | កំណត់ចំណាំ                                                                           |
+=======================+======================================================================================+
| បូក (``+``)           | ក៏អាចប្រើដើម្បីភ្ជាប់ string និង array ផងដែរ៖                                        |
|                       | - ``"hello" + " world"`` = ``hello world``                                           |
|                       | - ``[1, 2] + [3, 4]`` = ``[1, 2, 3, 4]``                                             |
+-----------------------+--------------------------------------------------------------------------------------+
| ដក (``-``)            |                                                                                      |
+-----------------------+--------------------------------------------------------------------------------------+
| គុណ (``*``)           |                                                                                      |
+-----------------------+--------------------------------------------------------------------------------------+
| ចែក (``/``)           | ធ្វើការចែកចំនួនគត់ ប្រសិនបើតួចែកទាំងពីរជាចំនួនគត់។                                   |
|                       | ប្រសិនបើមានយ៉ាងហោចណាស់មួយជាចំនួនទសភាគ (floating-point) វានឹងត្រឡប់តម្លៃជាចំនួនទសភាគ។ |
+-----------------------+--------------------------------------------------------------------------------------+
| សំណល់ (``%``)         | ត្រឡប់សំណល់នៃការចែកចំនួនគត់ (modulo)។                                                |
|                       | លទ្ធផលនឹងមានសញ្ញាដូចតួតំណាងចែក (dividend) ជានិច្ច។                                   |
+-----------------------+--------------------------------------------------------------------------------------+
| ឈ្នាប់ និង (``&&``)   | ត្រឡប់លទ្ធផលនៃប៊ូលីន AND។                                                            |
+-----------------------+--------------------------------------------------------------------------------------+
| ឈ្នាប់ ឬ (``||``)     | ត្រឡប់លទ្ធផលនៃប៊ូលីន OR។                                                             |
+-----------------------+--------------------------------------------------------------------------------------+
| បដិសេធ (``!``)        | ត្រឡប់លទ្ធផលនៃប៊ូលីន NOT។                                                            |
+-----------------------+--------------------------------------------------------------------------------------+

ដកឃ្លាជុំវិញប្រមាណវិធីគឺជាជម្រើសបន្ថែម។ ម្យ៉ាងទៀត សូមចងចាំថា `លំដាប់នៃប្រតិបត្តិការ <https://en.wikipedia.org/wiki/Order_of_operations>`__ ធម្មតាត្រូវបានអនុវត្ត។ ប្រើវង់ក្រចកដើម្បីបំពានលំដាប់នៃប្រតិបត្តិការប្រសិនបើចាំបាច់។

ប្រភេទ Variant ទាំងអស់ដែលគាំទ្រនៅក្នុង Godot អាចប្រើបាន៖ ចំនួនគត់, ចំនួនទសភាគ, string, array, dictionary, color, vector, …

Array និង dictionary អាចត្រូវបានចូលប្រើតាមលិបិក្រម (indexed) ដូចនៅក្នុង GDScript៖

::

    # Returns 1.
    [1, 2][0]

    # Returns 3. Negative indices can be used to count from the end of the array.
    [1, 3][-1]

    # Returns "green".
    {"favorite_color": "green"}["favorite_color"]

    # All 3 lines below return 7.0 (Vector3 is floating-point).
    Vector3(5, 6, 7)[2]
    Vector3(5, 6, 7)["z"]
    Vector3(5, 6, 7).z

ការបញ្ជូនអថេរទៅកាន់កន្សោម
--------------------------

អ្នកអាចបញ្ជូនអថេរទៅកាន់កន្សោម។ បន្ទាប់មក អថេរទាំងនេះនឹងអាចប្រើបាននៅក្នុង "បរិបទ" (context) របស់កន្សោម ហើយនឹងត្រូវបានជំនួសនៅពេលប្រើនៅក្នុងកន្សោម៖

::

    var expression = Expression.new()
    # Define the variable names first in the second parameter of `parse()`.
    # In this example, we use `x` for the variable name.
    expression.parse("20 + 2 * x", ["x"])
    # Then define the variable values in the first parameter of `execute()`.
    # Here, `x` is assigned the integer value 5.
    var result = expression.execute([5])
    print(result)  # 30

ទាំងឈ្មោះអថេរ និងតម្លៃអថេរ **ត្រូវតែ** កំណត់ជា array ទោះបីជាអ្នកកំណត់អថេរតែមួយក៏ដោយ។ ម្យ៉ាងទៀត ឈ្មោះអថេរ **ប្រកាន់អក្សរធំ-តូច (case-sensitive)**។

ការកំណត់ base instance សម្រាប់កន្សោម
--------------------------------------

តាមលំនាំដើម កន្សោមមាន base instance ជា ``null``។ នេះមានន័យថាកន្សោមមិនមាន base instance ភ្ជាប់ជាមួយវាទេ។

នៅពេលហៅ :ref:`Expression.execute() <class_Expression_method_execute>` អ្នកអាចកំណត់តម្លៃនៃប៉ារ៉ាម៉ែត្រ ``base_instance`` ទៅជា instance នៃវត្ថុជាក់លាក់មួយ ដូចជា ``self``, instance នៃស្គ្រីបផ្សេងទៀត ឬសូម្បីតែ singleton៖

::

    func double(number):
        return number * 2


    func _ready():
        var expression = Expression.new()
        expression.parse("double(10)")

        # This won't work since we're not passing the current script as the base instance.
        var result = expression.execute([], null)
        print(result)  # null

        # This will work since we're passing the current script (i.e. self)
        # as the base instance.
        result = expression.execute([], self)
        print(result)  # 20

ការភ្ជាប់ base instance អនុញ្ញាតឱ្យធ្វើដូចខាងក្រោម៖

- យោងទៅកាន់ថេរ (``const``) របស់ instance នៅក្នុងកន្សោម។
- យោងទៅកាន់អថេរសមាជិក (``var``) របស់ instance នៅក្នុងកន្សោម។
- ហៅវិធីសាស្ត្រដែលបានកំណត់នៅក្នុង instance និងប្រើតម្លៃត្រឡប់របស់ពួកវានៅក្នុងកន្សោម។

.. warning::

    ការកំណត់ base instance ទៅតម្លៃផ្សេងពី ``null`` អនុញ្ញាតឱ្យយោងទៅកាន់ថេរ អថេរសមាជិក និងហៅវិធីសាស្ត្រទាំងអស់ដែលបានកំណត់នៅក្នុងស្គ្រីបដែលភ្ជាប់ទៅ instance នោះ។ ការអនុញ្ញាតឱ្យអ្នកប្រើប្រាស់បញ្ចូលកន្សោមអាចបើកឱកាសឱ្យមានការក្លែងបន្លំនៅក្នុងហ្គេមរបស់អ្នក ឬអាចបង្កឱ្យមានភាពងាយរងគ្រោះផ្នែកសុវត្ថិភាព ប្រសិនបើអ្នកអនុញ្ញាតឱ្យ client តាមចិត្តដំណើរការកន្សោមនៅលើឧបករណ៍របស់អ្នកលេងផ្សេងទៀត។

ស្គ្រីបឧទាហរណ៍
--------------

ស្គ្រីបខាងក្រោមបង្ហាញពីអ្វីដែលថ្នាក់ Expression អាចធ្វើបាន៖

::

    const DAYS_IN_YEAR = 365
    var script_member_variable = 1000


    func _ready():
        # Constant boolean expression.
        evaluate("true && false")
        # Boolean expression with variables.
        evaluate("!(a && b)", ["a", "b"], [true, false])

        # Constant mathexpression.
        evaluate("2 + 2")
        # Math expression with variables.
        evaluate("x + y", ["x", "y"], [60, 100])

        # Call built-in method (built-in math function call).
        evaluate("deg_to_rad(90)")

        # Call user method (defined in the script).
        # We can do this because the expression execution is bound to `self`
        # in the `evaluate()` method.
        # Since this user method returns a value, we can use it in math expressions.
        evaluate("call_me() + DAYS_IN_YEAR + script_member_variable")
        evaluate("call_me(42)")
        evaluate("call_me('some string')")


    func evaluate(command, variable_names = [], variable_values = []) -> void:
        var expression = Expression.new()
        var error = expression.parse(command, variable_names)
        if error != OK:
            push_error(expression.get_error_text())
            return

        var result = expression.execute(variable_values, self)

        if not expression.has_execute_failed():
            print(str(result))


    func call_me(argument = null):
        print("\nYou called 'call_me()' in the expression text.")
        if argument:
            print("Argument passed: %s" % argument)

        # The method's return value is also the expression's return value.
        return 0

លទ្ធផលពីស្គ្រីបនឹងមានដូចតទៅ៖

::

    false
    true
    4
    160
    1.5707963267949

    You called 'call_me()' in the expression text.
    1365

    You called 'call_me()' in the expression text.
    Argument passed: 42
    0

    You called 'call_me()' in the expression text.
    Argument passed: some string
    0

អនុគមន៍ភ្ជាប់មកជាមួយ (Built-in functions)
------------------------------------------

វិធីសាស្ត្រទាំងអស់នៅក្នុង :ref:`Global Scope<class_@GlobalScope>` អាចប្រើបាននៅក្នុងថ្នាក់ Expression បើទោះបីជាគ្មាន base instance ត្រូវបានភ្ជាប់ទៅកន្សោមក៏ដោយ។ ប៉ារ៉ាម៉ែត្រ និងប្រភេទត្រឡប់ដូចគ្នាអាចប្រើបាន។

ទោះជាយ៉ាងណាក៏ដោយ ខុសពី GDScript ប៉ារ៉ាម៉ែត្រគឺ **ត្រូវការជានិច្ច** បើទោះបីជាពួកវាត្រូវបានបញ្ជាក់ថាជាជម្រើសបន្ថែម (optional) នៅក្នុងឯកសារយោងថ្នាក់ក៏ដោយ។ ផ្ទុយទៅវិញ ការរឹតត្បិតលើអាគុយម៉ង់នេះមិនអនុវត្តចំពោះអនុគមន៍ដែលបង្កើតដោយអ្នកប្រើប្រាស់ នៅពេលអ្នកភ្ជាប់ base instance ទៅកន្សោមនោះទេ។
