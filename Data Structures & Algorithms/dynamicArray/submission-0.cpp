class DynamicArray {
public:
    int* arr;
    int capacity;
    int numOfElements;

    DynamicArray(int capacity) {
        // allocate dyn mem with the capacity passed in
        arr = new int[capacity];
        // Update mem. vars
        numOfElements = 0;
        // use this to refer to our mem. vars
        this->capacity = capacity; 
    }

    // Dtor to delete arr
    ~DynamicArray(){
        delete[] arr;
    }

    int get(int i) {
        return arr[i];
    }

    void set(int i, int n) {
        arr[i] = n;
        return;
    }

    void pushback(int n) {
        // Can we even insert?
        if(numOfElements >= capacity){
            resize();
        }
        // Insert as normal
        arr[numOfElements] = n;
        numOfElements++;
        return;
    }

    int popback() {
        // Empty array
        if(numOfElements == 0) return -1;

        // Capture val and reduce numOfElements
        int res = arr[numOfElements -1];
        numOfElements--;
        return res;
    }

    void resize() {
        // Store the var
        int newCapacity = capacity * 2;
        // make a new int* array and a new int arr
        int* newArr = new int[newCapacity];
        // Iterate and assign
        for(int i = 0; i < numOfElements; i++){
            newArr[i] = arr[i];
        }
        // delete the arr
        delete[] arr;
        arr = newArr;
        // set the capacity
        capacity = newCapacity;
        return;
    }

    int getSize() {
        return numOfElements;
    }

    int getCapacity() {
        return capacity;
    }
};
