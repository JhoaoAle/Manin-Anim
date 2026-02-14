from manim import *
from math import sin, cos
import numpy as np 
from numpy import cos,sin,arange, pi
TAU = 2 * pi

class DynamismToObjects(Scene):
    def construct(self):
        sq = Square()
        sq.set_fill(TEAL, opacity=0.5)
        #sq.move_to(2.5* LEFT)
        sq.to_edge(LEFT, buff = 1)
        sq.rotate(45*DEGREES)

        def update_square(s, dt):
            s.shift(RIGHT*0.05)
            s.rotate(-2 * DEGREES)

        self.play(Create(sq))
        sq.add_updater(update_square)

        self.wait(5)

class UpdaterCircle(Scene):
    def construct(self):
        sq = Square()
        sq.set_fill(TEAL, opacity=0.5)
        sq.to_edge(LEFT, buff = 1)
        sq.rotate(45*DEGREES)

        circle = Circle().set_fill(RED, 0.5)
        circle.next_to(sq, DOWN, buff = 0.5)

        def update_square(s, dt):
            s.shift(RIGHT*0.05)
            s.set_width(abs(2*sin(self.time)))
        
        self.play(Create(sq), FadeIn(circle))
        sq.add_updater(update_square)
        circle.add_updater(lambda c: c.next_to(sq, DOWN, buff = 0.5))
        circle.add_updater(lambda c: c.set_width(sq.get_width()))

        self.wait(5)

class BouncingBall(Scene):
    def construct(self):
        width = 12
        height = 6
        box = Rectangle(width=width, height=height)
        box.set_stroke(width=8)
        ball = Dot(radius=0.15)

        ball.vx, ball.vy = 0.05, 0.05

        def update_ball(c, dt):
            right_point = c.get_right()[0]
            left_point = c.get_left()[0]
            top_point = c.get_top()[1]
            bottom_point = c.get_bottom()[1]
            if right_point >= width/2 or left_point <= -width/2:
                c.vx *= -1
            if top_point >= height/2 or bottom_point <= -height/2:
                c.vy *= -1   
            
            c.shift(c.vx*RIGHT + c.vy*UP)
        
        self.play(Create(ball), Create(box))
        ball.add_updater(update_ball)
        self.wait(10)

class RosePattern(VMobject):
    def __init__(self, radius: float = 2, k: float = 100, **kwargs):
        super().__init__(**kwargs)
        self.radius = radius
        self.k = k

        step_size = 0.05
        theta = np.arange(0, TAU + step_size, step_size)

        points = [
            [
                radius * cos(k*t) * cos(t),
                radius * cos(k*t) * sin(t),
                0
            ] for t in theta
        ]

        self.set_points_smoothly(points)




class ShowRosePattern(Scene):
    def construct(self):
        cs = [BLUE, WHITE, BLUE]
        rose = RosePattern(k = 10)
        rose.set_color([WHITE, BLUE])
        self.play(Create(rose), run_time = 5)
        self.wait()

def get_rose_pattern(
    k: float,
    colors: list = [WHITE, BLUE, WHITE, BLUE]
    ): 
        return RosePattern(k=k).set_color(colors)

class AnimatingWithUpdateFunc(Scene):
    def construct(self):
        rose = get_rose_pattern(k=0)
        rose.k = 0
        self.play(Create(rose))

        def update_pattern(pat, dt):
            pat.k += dt
            new_pat = get_rose_pattern(k=pat.k)
            pat.become(new_pat)
        
        rose.add_updater(update_pattern)

        self.wait(10)

class AnimatingWithValueTracker(Scene):
    def construct(self):
        track_k = ValueTracker(0)
        rose = get_rose_pattern(k=track_k.get_value())
        self. play(Create(rose))
        self.play(
            UpdateFromFunc(
                rose, lambda pat: pat.become(
                    get_rose_pattern(k = track_k.get_value())
                )
            ),
            track_k.animate.set_value(10),
            run_time = 5
        )
        '''
        def update_pattern(pat, dt):
            new_pat = get_rose_pattern(k=track_k.get_value())
            pat.become(new_pat)
        
        rose.add_updater(update_pattern)
        
        
        
        self.play(
            track_k.animate.set_value(15),
            run_time = 10
        )
        '''

class AnimatingWithForLoop(Scene):
    def construct(self):
        rose = get_rose_pattern(k=0)
        self. play(Create(rose))

        k_increment= 0.01
        for k in np.arange(0,21,k_increment):
            self.play(
                rose.animate.become(get_rose_pattern(k)),
                run_time=k_increment
            )

#TODO: Create Scene with different Polars construction