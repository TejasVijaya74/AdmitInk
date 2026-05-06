from langsmith import Client
from essay_agent.graph.workflow import create_essay_workflow

client = Client()

def run_benchmarks():
    app = create_essay_workflow()
    dataset_name = "College_Essay_Samples"
    
    # Run the graph against a stored dataset of real student stories
    for example in client.list_examples(dataset_name=dataset_name):
        app.invoke({"messages": [example.inputs["story"]]})
        print(f"Benchmarked: {example.inputs['story'][:50]}...")

if __name__ == "__main__":
    run_benchmarks()
