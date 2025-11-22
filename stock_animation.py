from manim import *
import numpy as np

class StockTradingAnimation(Scene):
    def construct(self):
        # Title section
        title = Text("Best Time to Buy and Sell Stock II", font_size=36, color=BLUE)
        self.play(Write(title))
        self.wait(1)
        self.play(FadeOut(title))
        
        # Show prices
        prices = [7, 1, 5, 3, 6, 4]
        prices_text = Text(f"Prices: {prices}", font_size=24)
        self.play(Write(prices_text))
        self.wait(1)
        
        # Calculate profit
        profit = 0
        for i in range(1, len(prices)):
            if prices[i] > prices[i-1]:
                profit += prices[i] - prices[i-1]
        
        # Show result
        result_text = Text(f"Maximum Profit: {profit}", font_size=28, color=GREEN)
        result_text.next_to(prices_text, DOWN, buff=0.5)
        self.play(Write(result_text))
        self.wait(2)
        
        # Simple explanation
        explanation = Text("Buy when price increases from previous day!", font_size=20, color=YELLOW)
        explanation.next_to(result_text, DOWN, buff=0.5)
        self.play(Write(explanation))
        self.wait(2)

class SimpleCode(Scene):
    def construct(self):
        title = Text("Algorithm Code", font_size=32, color=BLUE)
        self.play(Write(title))
        self.wait(1)
        
        code = '''
def maxProfit(prices):
    profit = 0
    for i in range(1, len(prices)):
        if prices[i] > prices[i-1]:
            profit += prices[i] - prices[i-1]
    return profit
'''
        code_text = Text(code, font="Monospace", font_size=18, color=WHITE)
        code_text.next_to(title, DOWN, buff=0.5)
        self.play(Write(code_text))
        self.wait(3)
