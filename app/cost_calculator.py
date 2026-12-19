class CostCalculator:

    def __init__(self, input_price, output_price):

        self.input_price = input_price
        self.output_price = output_price

    def calculate(self, input_tokens, output_tokens):

        input_cost = (
            input_tokens * self.input_price / 1_000_000
        )

        output_cost = (
            output_tokens * self.output_price / 1_000_000
        )

        return {
            "input_cost": input_cost,
            "output_cost": output_cost,
            "total_cost": input_cost + output_cost
        }