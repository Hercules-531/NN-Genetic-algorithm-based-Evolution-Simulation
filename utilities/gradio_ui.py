
import gradio as gr
import matplotlib.pyplot as plt
from typing import Tuple

from engine.simulation_engine import SimulationEngine
from utilities.visualizer import Visualizer
from utilities.data_persistence import DataPersistence
from utilities.config_manager import ConfigManager


class GradioUI:
   
    
    def __init__(self):
        self.config_manager = ConfigManager()
        self.engine = None
        self.visualizer = None
        self.persistence = DataPersistence()
        self.auto_running = False
        self.stop_auto_run = False
        
        self._initialize_simulation()
    
    def _initialize_simulation(self) -> None:
        config = self.config_manager.get_all()
        
        self.engine = SimulationEngine(
            grid_size=config['grid_size'],
            initial_predator_count=config['initial_predator_count'],
            initial_prey_count=config['initial_prey_count'],
            initial_food_count=config['initial_food_count'],
            steps_per_generation=config['steps_per_generation'],
            vision_range=config['vision_range'],
            mutation_rate=config['mutation_rate']
        )
        
        self.visualizer = Visualizer(
            grid_size=config['grid_size'],
            fig_size=config['fig_size']
        )
    
    def step_generation(self) -> Tuple:
        stats = self.engine.run_generation()
        self.persistence.auto_save(self.engine, save_interval=10)
        state = self.engine.get_current_state()
        
        map_fig = self.visualizer.render_with_stats(state, stats)
        pop_fig = self._create_population_graph()
        energy_fig = self._create_energy_graph()
        health_fig = self._create_health_graph()
        stats_text = self._format_stats(stats)
        
        return map_fig, pop_fig, energy_fig, health_fig, stats_text
    
    def reset_simulation(
        self,
        grid_size: int,
        predator_count: int,
        prey_count: int,
        food_count: int,
        vision_range: float,
        mutation_rate: float
    ) -> Tuple:
        self.config_manager.update_config({
            'grid_size': grid_size,
            'initial_predator_count': predator_count,
            'initial_prey_count': prey_count,
            'initial_food_count': food_count,
            'vision_range': vision_range,
            'mutation_rate': mutation_rate
        })
        
        self._initialize_simulation()
        state = self.engine.get_current_state()
        stats = self.engine._collect_stats()
        
        map_fig = self.visualizer.render_with_stats(state, stats)
        pop_fig = self._create_population_graph()
        energy_fig = self._create_energy_graph()
        health_fig = self._create_health_graph()
        stats_text = self._format_stats(stats)
        
        return map_fig, pop_fig, energy_fig, health_fig, stats_text, "Simulation reset!"
    
    def quick_start(self) -> Tuple:
        quick_config = self.config_manager.get_quick_start_config()
        
        return (
            quick_config['grid_size'],
            quick_config['initial_predator_count'],
            quick_config['initial_prey_count'],
            quick_config['initial_food_count'],
            quick_config['vision_range'],
            quick_config['mutation_rate']
        )
    
    def skip_generations(self, num_generations: int) -> Tuple:
        for _ in range(num_generations):
            self.engine.run_generation()
            self.persistence.auto_save(self.engine, save_interval=10)
        
        state = self.engine.get_current_state()
        final_stats = self.engine.history[-1] if self.engine.history else self.engine._collect_stats()
        
        map_fig = self.visualizer.render_with_stats(state, final_stats)
        pop_fig = self._create_population_graph()
        energy_fig = self._create_energy_graph()
        health_fig = self._create_health_graph()
        stats_text = self._format_stats(final_stats)
        
        return map_fig, pop_fig, energy_fig, health_fig, stats_text
    
    def auto_run_live(self):
        self.stop_auto_run = False
        self.auto_running = True
        
        for i in range(50):
            if self.stop_auto_run:
                self.auto_running = False
                break
                
            stats = self.engine.run_generation()
            self.persistence.auto_save(self.engine, save_interval=10)
            
            state = self.engine.get_current_state()
            map_fig = self.visualizer.render_with_stats(state, stats)
            pop_fig = self._create_population_graph()
            energy_fig = self._create_energy_graph()
            health_fig = self._create_health_graph()
            stats_text = self._format_stats(stats)
            
            yield map_fig, pop_fig, energy_fig, health_fig, stats_text
        
        self.auto_running = False
    
    def stop_auto_run_fn(self):
        self.stop_auto_run = True
        return "Auto-run stopped!"
    
    def _create_population_graph(self) -> plt.Figure:
        fig, ax = plt.subplots(figsize=(8, 4))
        
        if not self.engine.history:
            ax.text(0.5, 0.5, 'No data yet', ha='center', va='center', fontsize=14)
            ax.set_title('Population vs. Generation')
            return fig
        
        generations = [h['generation'] for h in self.engine.history]
        predator_counts = [h['predator_count'] for h in self.engine.history]
        prey_counts = [h['prey_count'] for h in self.engine.history]
        
        ax.plot(generations, predator_counts, 'r-', linewidth=2, marker='o', label='Predators')
        ax.plot(generations, prey_counts, 'g-', linewidth=2, marker='o', label='Prey')
        
        ax.set_xlabel('Generation', fontsize=12)
        ax.set_ylabel('Population Count', fontsize=12)
        ax.set_title('Population vs. Generation', fontsize=14, fontweight='bold')
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        return fig
    
    def _create_energy_graph(self) -> plt.Figure:
        fig, ax = plt.subplots(figsize=(8, 4))
        
        if not self.engine.history:
            ax.text(0.5, 0.5, 'No data yet', ha='center', va='center', fontsize=14)
            ax.set_title('Average Energy vs. Generation')
            return fig
        
        generations = [h['generation'] for h in self.engine.history]
        pred_energy = [h['avg_predator_energy'] for h in self.engine.history]
        prey_energy = [h['avg_prey_energy'] for h in self.engine.history]
        
        ax.plot(generations, pred_energy, 'r-', linewidth=2, marker='s', label='Predators')
        ax.plot(generations, prey_energy, 'g-', linewidth=2, marker='s', label='Prey')
        
        ax.set_xlabel('Generation', fontsize=12)
        ax.set_ylabel('Average Energy', fontsize=12)
        ax.set_title('Average Energy vs. Generation', fontsize=14, fontweight='bold')
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        return fig
    
    def _create_health_graph(self) -> plt.Figure:
        fig, ax = plt.subplots(figsize=(8, 4))
        
        if not self.engine.history:
            ax.text(0.5, 0.5, 'No data yet', ha='center', va='center', fontsize=14)
            ax.set_title('Average Health vs. Generation')
            return fig
        
        generations = [h['generation'] for h in self.engine.history]
        pred_health = [h['avg_predator_health'] for h in self.engine.history]
        prey_health = [h['avg_prey_health'] for h in self.engine.history]
        
        ax.plot(generations, pred_health, 'r-', linewidth=2, marker='^', label='Predators')
        ax.plot(generations, prey_health, 'g-', linewidth=2, marker='^', label='Prey')
        
        ax.set_xlabel('Generation', fontsize=12)
        ax.set_ylabel('Average Health', fontsize=12)
        ax.set_title('Average Health vs. Generation', fontsize=14, fontweight='bold')
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        return fig
    
    def _format_stats(self, stats: dict) -> str:
        return f"""
**Generation {stats['generation']}**

**Population:**
- Predators: {stats['predator_count']}
- Prey: {stats['prey_count']}
- Food Remaining: {stats['food_remaining']}

**Performance:**
- Total Kills: {stats['total_kills']}
- Total Food Eaten: {stats['total_food_eaten']}
- Best Predator Fitness: {stats['best_predator_fitness']:.2f}
- Best Prey Fitness: {stats['best_prey_fitness']:.2f}

**Averages:**
- Predator Energy: {stats['avg_predator_energy']:.1f}
- Prey Energy: {stats['avg_prey_energy']:.1f}
- Predator Health: {stats['avg_predator_health']:.1f}
- Prey Health: {stats['avg_prey_health']:.1f}
"""
    
    def launch(self) -> None:
        dark_theme = gr.themes.Base(
            primary_hue="blue",
            secondary_hue="cyan",
            neutral_hue="slate",
        ).set(
            body_background_fill="*neutral_950",
            body_background_fill_dark="*neutral_950",
            block_background_fill="*neutral_900",
            block_background_fill_dark="*neutral_900",
            block_label_background_fill="*neutral_800",
            block_label_background_fill_dark="*neutral_800",
            input_background_fill="*neutral_800",
            input_background_fill_dark="*neutral_800",
            button_primary_background_fill="*primary_600",
            button_primary_background_fill_hover="*primary_700",
            button_secondary_background_fill="*neutral_700",
            button_secondary_background_fill_hover="*neutral_600",
        )
        
        with gr.Blocks(title="Neuroevolution Predator-Prey Ecosystem", theme=dark_theme) as app:
            
            gr.Markdown("""
            # Neuroevolution Predator-Prey Ecosystem
            
            Watch agents evolve neural network "brains" using genetic algorithms (no backpropagation!).
            **Predators** (red) learn to hunt **Prey** (green), while prey learn to find **Food** (blue) and avoid danger.
            
            > **How it works:** Agents with higher fitness scores pass their neural network weights to the next generation with mutations.
            > Over generations, you'll see emergent behaviors like predators chasing prey and prey fleeing from predators.
            """)
            
            with gr.Row():
                with gr.Column(scale=2):
                    gr.Markdown("### Live Map")
                    map_plot = gr.Plot(label="Simulation Grid")
                
                with gr.Column(scale=1):
                    gr.Markdown("### Current Stats")
                    stats_display = gr.Markdown()
            
            gr.Markdown("### Real-Time Analytics")
            
            with gr.Row():
                pop_plot = gr.Plot(label="Population vs. Generation")
                energy_plot = gr.Plot(label="Average Energy vs. Generation")
            
            health_plot = gr.Plot(label="Average Health vs. Generation")
            
            gr.Markdown("---")
            gr.Markdown("### Controls")
            
            with gr.Row():
                step_btn = gr.Button("Manual Step (1 Generation)", variant="primary", size="lg")
                auto_run_btn = gr.Button("Auto-Run (Live Updates)", variant="primary", size="lg")
                stop_btn = gr.Button("Stop Auto-Run", variant="stop", size="lg")
            
            with gr.Row():
                skip_btn = gr.Button("Skip 10 Iterations", variant="secondary", size="lg")
                reset_btn = gr.Button("Reset Simulation", variant="secondary")
                quick_start_btn = gr.Button("Quick Start Config", variant="secondary")
            
            reset_msg = gr.Textbox(label="Status", interactive=False)
            
            gr.Markdown("---")
            gr.Markdown("### Parameters")
            gr.Markdown("""
            **Tooltip Guide:**
            - **Grid Size:** Smaller grids = more frequent interactions
            - **Vision Range:** How far agents can sense (larger = smarter decisions)
            - **Mutation Rate:** Higher = more exploration, lower = fine-tuning
            """)
            
            with gr.Row():
                grid_slider = gr.Slider(15, 50, value=25, step=1, label="Grid Size")
                vision_slider = gr.Slider(3, 10, value=7, step=0.5, label="Vision Range")
            
            with gr.Row():
                pred_slider = gr.Slider(5, 20, value=8, step=1, label="Initial Predators")
                prey_slider = gr.Slider(10, 50, value=20, step=1, label="Initial Prey")
                food_slider = gr.Slider(10, 50, value=15, step=1, label="Initial Food")
            
            mutation_slider = gr.Slider(0.01, 0.5, value=0.1, step=0.01, label="Mutation Rate")
            
            gr.Markdown("---")
            gr.Markdown("""
            ### Metric Definitions
            
            - **Energy:** Depletes with movement. Predators gain energy from catching prey; prey gain energy from eating food.
            - **Health:** Represents durability. Currently tracks survival status.
            - **Fitness:** Score used for evolution. Rewards successful actions AND proximity to goals (critical for early learning).
            """)
            
            step_btn.click(
                fn=self.step_generation,
                inputs=[],
                outputs=[map_plot, pop_plot, energy_plot, health_plot, stats_display]
            )
            
            auto_run_btn.click(
                fn=self.auto_run_live,
                inputs=[],
                outputs=[map_plot, pop_plot, energy_plot, health_plot, stats_display]
            )
            
            stop_btn.click(
                fn=self.stop_auto_run_fn,
                inputs=[],
                outputs=[reset_msg]
            )
            
            skip_btn.click(
                fn=lambda: self.skip_generations(10),
                inputs=[],
                outputs=[map_plot, pop_plot, energy_plot, health_plot, stats_display]
            )
            
            reset_btn.click(
                fn=self.reset_simulation,
                inputs=[grid_slider, pred_slider, prey_slider, food_slider, vision_slider, mutation_slider],
                outputs=[map_plot, pop_plot, energy_plot, health_plot, stats_display, reset_msg]
            )
            
            quick_start_btn.click(
                fn=self.quick_start,
                inputs=[],
                outputs=[grid_slider, pred_slider, prey_slider, food_slider, vision_slider, mutation_slider]
            )
            
            def init_display():
                return self.step_generation()
            
            app.load(
                fn=init_display,
                inputs=[],
                outputs=[map_plot, pop_plot, energy_plot, health_plot, stats_display]
            )
        
        return app.launch(share=True, server_name="127.0.0.1", inbrowser=False)


if __name__ == "__main__":
    ui = GradioUI()
    ui.launch()
