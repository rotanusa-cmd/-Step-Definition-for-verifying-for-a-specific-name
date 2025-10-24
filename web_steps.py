from behave import then

@then('I should see "{text}" on the page')
def step_impl(context, text):
  
    page_source = context.browser.page_source
    assert text in page_source, f"Expected text '{text}' not found on the page!"
