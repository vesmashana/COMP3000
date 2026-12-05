#main - program flow and etc 
#data flow and control flow is handled here
from importlib import import_module

initiation_module = import_module("Program_components.1_initiation")
crawler_module = import_module("Program_components.2_crawler")
passive_checks_module = import_module("Program_components.3_passive_checks")
website_representation_module = import_module("Program_components.4_website_representation")
feedback_interpretation_module = import_module("Program_components.5_feedback_interpretation")
attack_tree_module = import_module("Program_components.6_attack_tree")
task_generation_module = import_module("Program_components.7_task_generation")
probing_validation_module = import_module("Program_components.8_probing_validation")
evidence_update_module = import_module("Program_components.9_evidence_update")


def main():
    url = initiation_module.initiation()
    crawler_module.initial_crawl(url)

if __name__ == "__main__":
    main()