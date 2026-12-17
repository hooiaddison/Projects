// COMSC 200 ASSIGNMENT 5B.cpp : This file contains the 'main' function. Program execution begins and ends there.
//

#include <iostream>
using namespace std;
/* Write a program that implements class Array according to the class diagram and following element descriptions:
    values - a pointer to a dynamically allocated array of n values.
    length - the length of the array.
    out_of_range - a public, nested class used for exception handling.
    constructor - initializes length with it's argument and dynamically allocates an array of values containing length elements.
    destructor - deletes the array
    at - returns the element at index i, by reference. This works just like overloading operator[]. 
    If the index i is out of bounds (< 0 or >= length), the function throws an out_of_range exception.
    size - returns length
    swap - swaps the values pointer and the length variable with the argument array.
*/


template <class T>
class Array
{
private:
    T* values;
    unsigned short length;

public:
    class out_of_range {};
    Array(unsigned short s)
    {
        length = s;
        values = new T[length];
    }
    ~Array()
    {
        delete[] values;
    }
    T& at(short i) const 
    { 
        if (i < 0 || i >= length) {
            throw out_of_range();
        }
        return values[i]; 
    }
    unsigned short size() const { return length; }
    void swap(Array& other)
    {
        T* temp = values;
        values = other.values;
        other.values = temp;

        unsigned short templength = length;
        length = other.length;
        other.length = templength;
    }

};


/*Demonstrate the class in a program that creates and populates two Array objects with ints using the at function.
Then, display the contents of the Arrays using at and the lengths of the Arrays using size.
Then, swap the Arrays using swap.
Finally, test the exception handling by attempting to access an Array element that doesn't exist by using at.
*/

int main()
{
    // create two arrays
    Array<int> array1(5);
    Array<int> array2(6);

    // use at
    for (int i = 0; i < array1.size(); i++)
        array1.at(i) = i + 1;
    
    for (int i = 0; i < array2.size(); i++)
        array2.at(i) = (i + 1) * 10;

    // display 
    cout << "Array 1: ";
    for (int i = 0; i < array1.size(); i++)
    {
        cout << array1.at(i) << " ";
    }
    cout << endl;
    cout << "Total values: " << array1.size() << endl;

    cout << endl;
    cout << "Array 2: ";
    for (int i = 0; i < array2.size(); i++)
    {
        cout << array2.at(i) << " ";
    }
    cout << endl;
    cout << "Total values: " << array2.size() << endl;

    // swap arrays
    array1.swap(array2);

    cout << endl;
    cout << "Array 1: ";
    for (int i = 0; i < array1.size(); i++)
    {
        cout << array1.at(i) << " ";
    }
    cout << endl;
    cout << "Total values: " << array1.size() << endl;

    cout << endl;
    cout << "Array 2: ";
    for (int i = 0; i < array2.size(); i++)
    {
        cout << array2.at(i) << " ";
    }
    cout << endl;
    cout << "Total values: " << array2.size() << endl;


    // try and catch
    try {
        cout << "Attempt to access an element doesn't exist:" << endl;
    }
    catch (Array<int>::out_of_range)
    {
        cout << "Index out of range" << endl;
    }

    return 0;
}
