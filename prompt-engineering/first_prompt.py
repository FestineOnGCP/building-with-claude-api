import helpers.chat_utils as cu
import helpers.prompt_egineering as pe

evaluator = pe.PromptEvaluator(max_concurrent_tasks=1)

dataset = evaluator.generate_dataset(
    # Describe the purpose or goal of the prompt you're trying to test
    task_description="Write a compact, concise 1 day meal plan for a single athlete",
    # Describe the different inputs that your prompt requires
    prompt_inputs_spec={
        "height": "Athlete's height in cm",
        "weight": "Athlete's weight in kg",
        "goal": "Goal of the athlete",
        "restrictions": "Dietary restrictions of the athlete",
    },
    # Where to wrtie the generated dataset
    output_file="dataset.json",
    # Number of test cases to generate (recomment keeping this low if you're getting rate limit errors)
    num_cases=3
)

def run_prompt(prompt_inputs):
    prompt = f"""
    Generate a one-day meal plan for an athlete that meets their dietary restrictions.

    <athlete_information>
    - Height: {prompt_inputs["height"]}
    - Weight: {prompt_inputs["weight"]}
    - Goal: {prompt_inputs["goal"]}
    - Dietary restrictions: {prompt_inputs["restrictions"]}
    </athlete_information>

    Guidelines:
    1. Include accurate daily calorie amount
    2. Show protein, fat, and carb amounts
    3. Specify when to eat each meal
    4. Use only foods that fit restrictions
    5. List all portion sizes in grams
    6. Keep budget-friedly if mentioned

    Below is a sample example input and an ideal output
    <sample_input>
    height: 180
    weight: 75
    goal: gain muscle mass
    restrictions: vegetarian, gluten-free
    </sample_input>
    <ideal_output>
    Based on the athlete's profile, I have developed a one-day meal plan that meets their dietary needs and goal. We'll aim for muscle mass gain while accommodating their vegetarian and gluten-free restrictions.

    ### Athlete Information:
    - Height: 180 cm
    - Weight: 75 kg
    - Goal: Muscle Mass Gain
    - Dietary Restrictions: Vegetarian, Gluten-Free

    ### Guidelines:
    1. **Daily Calorie Intake:** 3200 kcal (based on an estimated basal metabolic rate of 1800 kcal + activity (1500 kcal))
    2. **Protein Intake:** 1.6g per kg of body weight = 120g
    3. **Fat Intake:** 25% of total calories = 800 kcal (approximately 44g)
    4. **Carbohydrate Intake:** 75% of total calories = 2400 kcal (approximately 300g)

    ### Meal Plan:

    #### Breakfast:
    - **Oatmeal with Almond Milk and Chia Seeds**
    - 1 cup of gluten-free oats (about 40g)
    - 2 tbsp of almond butter (about 40g)
    - 1 tbsp of chia seeds (about 15g)
    - 200ml of almond milk (about 200g)
    - 2 strawberries, fresh (about 100g)
    - **Calories:** ~280 kcal
    - **Protein:** 10g
    - **Carbs:** 42g
    - **Fat:** 12g

    **Time to Eat:** 7:30 AM

    #### Mid-Morning Snack:
    - **Sliced Apple with Peanut Butter**
    - 1 medium apple (about 150g)
    - 1 tbsp of peanut butter (about 10g)
    - **Calories:** ~120 kcal
    - **Protein:** 2g
    - **Carbs:** 25g
    - **Fat:** 7g

    **Time to Eat:** 10:00 AM

    #### Lunch:
    - **Quinoa Salad with Lentils**
    - 1/2 cup of quinoa (about 80g)
    - 1 cup of cooked lentils (about 100g)
    - 1 cup of mixed vegetables (like spinach, bell peppers, onions, and tomatoes) (about 150g)
    - 2 tbsp of olive oil
    - 1 tbsp of lemon juice
    - Salt and pepper to taste
    - **Calories:** ~350 kcal
    - **Protein:** 20g
    - **Carbs:** 40g
    - **Fat:** 12g

    **Time to Eat:** 1:00 PM

    #### Mid-Afternoon Snack:
    - **Fruit Salad with Yogurt**
    - 1 cup of fresh berries (like strawberries, raspberries, blueberries) (about 100g)
    - 1/2 cup of Greek yogurt (about 60g)
    - 1 tbsp of honey (about 15g)
    - **Calories:** ~150 kcal
    - **Protein:** 4g
    - **Carbs:** 25g
    - **Fat:** 4g

    **Time to Eat:** 4:00 PM

    #### Dinner:
    - **Vegetable Stir-Fry with Tofu**
    - 1/2 cup of firm tofu (about 50g)
    - 1 cup of mixed vegetables (like broccoli, carrots, bok choy, and snap peas) (about 120g)
    - 1 tbsp of vegetable oil
    - 1 tsp of sesame oil
    - 1 tsp of soy sauce
    - Salt and pepper to taste
    - **Calories:** ~300 kcal
    - **Protein:** 20g
    - **Carbs:** 15g
    - **Fat:** 7g

    **Time to Eat:** 6:00 PM

    #### Late Night Snack (optional, depending on caloric intake):
    - **Roasted Chickpeas**
    - 1 cup of chickpeas (about 100g)
    - 1 tbsp of olive oil
    - Salt to taste
    - **Calories:** ~200 kcal
    - **Protein:** 5g
    - **Carbs:** 10g
    - **Fat:** 7g
    </ideal_output>
    This example is ideal because The meal plan successfully meets all mandatory requirements and most secondary criteria.mk
    """

    messages = []
    cu.add_user_message(messages, prompt)

    return cu.chat_stream(messages)

results = evaluator.run_evaluation(
    run_prompt_function=run_prompt,
    dataset_file="dataset.json",
    extra_criteria="""
    The output should include:
    - Daily caloric total
    - Macronutrient breakdown
    - Meals with exact foods, portions, and timing
    """,
)
    