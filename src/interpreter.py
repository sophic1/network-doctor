def interpret(results):
    report = ""
    for result in results:
        if result.success:
            report = report + str(result.type) + " check: Passed\n"
        else:
            report = report + str(result.type) + " check: Failed\n\n"
            report = report + "Diagnosis: \n" + result.message + "\n\n"
    return report


