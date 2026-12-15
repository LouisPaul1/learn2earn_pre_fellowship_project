# TEST OUTCOME

    PS C:\Users\User\Desktop\practice\Learn2earn_projects\studycircle_final_project> python -m pytest -v
========================================================= test session starts ==========================================================
platform win32 -- Python 3.15.2, pytest-9.2.0, pluggy-1.7.0 -- C:\Program Files\Python315\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\User\Desktop\practice\Learn2earn_projects\studycircle_final_project
collected 11 items

tests/test_studycircle.py::test_add_learner_success                                           PASSED  [  9%]

tests/test_studycircle.py::test_blank_name_is_rejected                                        PASSED  [ 18%]

tests/test_studycircle.py::test_duplicate_id_is_rejected                                      PASSED  [ 27%]

tests/test_studycircle.py::test_goal_must_be_positive_integer                                 PASSED  [ 36%]

tests/test_studycircle.py::test_goal_for_unknown_learner_is_rejected                          PASSED  [ 45%]

tests/test_studycircle.py::test_session_with_negative_minutes_is_rejected                     PASSED  [ 54%]

tests/test_studycircle.py::test_session_with_invalid_date_is_rejected                         PASSED  [ 63%]

tests/test_studycircle.py::test_valid_sessions_total_and_progress                             PASSED  [ 72%]

tests/test_studycircle.py::test_zero_target_progress_returns_message                          PASSED  [ 81%]

tests/test_studycircle.py::test_goal_is_updated_not_duplicated                                PASSED  [ 90%]

tests/test_studycircle.py::test_session_data_is_saved_as_json_list                            PASSED  [100%]

========================================================== 11 passed in 0.70s ==========================================================
PS C:\Users\User\Desktop\practice\Learn2earn_projects\studycircle_final_project>
