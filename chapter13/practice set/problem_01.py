#  Create two virtual environments, install few packages in the first one. How do you 
# create a similar environment in the second one? 

'''
Docstring for problem_01
for creating the virtual environment 
ensure that u have installed virtual environment using the pip
open terminal in vs code 
run command : pip install virtualenv
then virtualenv write_name_of_env_u_want_to_create
once done activate your env within the terminal itself by running the command 
.\virtual_env_name\Scripts\activate.ps1
when u run this the environment will be activated
now install the packages u want to install using pip install package_name
once done then write the command 
pip freeze requirements.txt
it will enlist all the packaegs installed in the virtual environment and create a txt file with the name and version of the packages
then deactivate ur virtual env by writing the command : deactivate 

then create another environment following the above steps and activate it 
then to recreate the same env u can simply run this command and all the packages of the previous environment will be installed in the new one
command :
pip install -r requirements.txt
and VOILA, the replica of the previous env is now ready 

NOTE
if u want to to all this in the terminal just go to desired folder right click and open in terminal and follow the exact same commands 
'''